# Remove a legenda queimada usando o fundo REAL de quadros vizinhos (alinhados por homografia);
# só o que nunca aparece limpo é reconstruído por inpainting.
import cv2, numpy as np, sys, os, glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from limpa_aj import mask_of
d=sys.argv[1]; fs=sorted(glob.glob(d+'/*.jpg')); N=len(fs)
imgs=[cv2.imread(p) for p in fs]; h,w=imgs[0].shape[:2]
masks=[]
for im in imgs:
    m=mask_of(im); masks.append(m if m is not None else np.zeros((h,w),np.uint8))
# máscara um pouco maior (pega o anti-aliasing das letras)
masks=[cv2.dilate(m,np.ones((5,5),np.uint8)) if m.any() else m for m in masks]
MBIG=[cv2.dilate(m,np.ones((13,13),np.uint8)) if m.any() else m for m in masks]
orb=cv2.ORB_create(1500); FEAT={}
def feat(i):
    if i not in FEAT:
        g=cv2.cvtColor(imgs[i],cv2.COLOR_BGR2GRAY); fm=np.full((h,w),255,np.uint8)
        fm[int(h*0.58):int(h*0.69)]=0          # ignora a faixa da legenda
        FEAT[i]=orb.detectAndCompute(g,fm)
    return FEAT[i]
bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
def homog(j,i):
    kj,dj=feat(j); ki,di=feat(i)
    if dj is None or di is None or len(kj)<20 or len(ki)<20: return None
    ms=sorted(bf.match(dj,di),key=lambda m:m.distance)[:300]
    if len(ms)<20: return None
    a=np.float32([kj[m.queryIdx].pt for m in ms]); b=np.float32([ki[m.trainIdx].pt for m in ms])
    H,inl=cv2.findHomography(a,b,cv2.RANSAC,3.0)
    if H is None or inl.sum()<15: return None
    return H
out=[]
K9=np.ones((17,17),np.uint8)
for i in range(N):
    M=masks[i]
    if not M.any(): out.append(imgs[i]); continue
    res=imgs[i].copy(); need=M>0
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(M,np.ones((3,9),np.uint8)))
    comps=[]
    for c in range(1,n):
        x,y,ww,hh,_a=st[c]; x0,y0=max(0,x-12),max(0,y-12); x1,y1=min(w,x+ww+12),min(h,y+hh+12)
        comps.append((c,x0,y0,x1,y1))
    pend=set(c for c,*_ in comps)
    order=sorted([j for j in range(max(0,i-45),min(N,i+46)) if j!=i],key=lambda j:abs(j-i))
    tries=0
    for j in order:
        if not pend or tries>14: break
        tries+=1
        H=homog(j,i)
        if H is None: continue
        wj=cv2.warpPerspective(imgs[j],H,(w,h),flags=cv2.INTER_LINEAR,borderValue=(0,0,0))
        mj=cv2.warpPerspective(MBIG[j],H,(w,h),flags=cv2.INTER_NEAREST,borderValue=255)
        valid=cv2.warpPerspective(np.full((h,w),255,np.uint8),H,(w,h),flags=cv2.INTER_NEAREST,borderValue=0)
        bj,gj,rj=[wj[:,:,k].astype(int) for k in range(3)]
        good=(mj==0)&(valid>0)&~((rj-gj>60)&(bj-gj>30)&(rj>140))
        for c,x0,y0,x1,y1 in comps:
            if c not in pend: continue
            reg=(lab[y0:y1,x0:x1]==c)&need[y0:y1,x0:x1]
            if not reg.any(): pend.discard(c); continue
            if not good[y0:y1,x0:x1][reg].all(): continue      # precisa cobrir a letra inteira
            ring=(cv2.dilate(reg.astype(np.uint8),K9)>0)&~need[y0:y1,x0:x1]&(M[y0:y1,x0:x1]==0)&good[y0:y1,x0:x1]
            if ring.sum()<25: continue
            diff=np.abs(wj[y0:y1,x0:x1].astype(int)-imgs[i][y0:y1,x0:x1].astype(int)).mean(axis=2)[ring].mean()
            if diff>5.5: continue                                 # não encaixa (objeto em movimento)
            sub=res[y0:y1,x0:x1]; sub[reg]=wj[y0:y1,x0:x1][reg]; need[y0:y1,x0:x1][reg]=False; pend.discard(c)
    if need.any(): res=cv2.inpaint(res,need.astype(np.uint8)*255,4,cv2.INPAINT_NS)
    soft=np.maximum(cv2.GaussianBlur(M.astype(np.float32)/255,(0,0),1.5),(M>0).astype(np.float32))[...,None]
    out.append((res.astype(float)*soft+imgs[i].astype(float)*(1-soft)).astype(np.uint8))
for p,im in zip(fs,out): cv2.imwrite(p,im,[cv2.IMWRITE_JPEG_QUALITY,93])
print(os.path.basename(d),N,'ok')
