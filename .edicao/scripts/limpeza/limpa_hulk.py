# limpeza do Reel do Hulk Vermelho: legenda (meio-baixo), textos do topo (janelas), seta vermelha e marca d'água do TikTok
import cv2, numpy as np, sys, os, glob
sys.path.insert(0,'/tmp/claude-0/-home-user-repositoryteste/03509a63-df58-5237-aac4-1e19e7fca250/scratchpad/aj')
os.environ.setdefault('LAMA_THREADS','1')
import lama_clean as L
def text_rect(img,Y0,Y1,colors=('white','yellow'),need_dark=True,center=True):
    h,w=img.shape[:2]; y0,y1=int(h*Y0),int(h*Y1); band=img[y0:y1]
    hsv=cv2.cvtColor(band,cv2.COLOR_BGR2HSV); lum=cv2.cvtColor(band,cv2.COLOR_BGR2GRAY).astype(int)
    b,g,r=[band[:,:,k].astype(int) for k in range(3)]
    cand=np.zeros(lum.shape,bool)
    if 'white' in colors: cand|=(lum>200)&(hsv[:,:,1]<60)
    if 'yellow' in colors: cand|=(r>190)&(g>150)&(b<120)&(g>0.7*r)
    if need_dark:
        near=cv2.dilate((lum<60).astype(np.uint8),np.ones((7,7),np.uint8)).astype(bool)
        edge=cv2.dilate((cv2.Canny(band,80,200)>0).astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)
        cand&=near&edge
    rows=np.where(cand.mean(axis=1)>0.012)[0]
    if len(rows)<6: return None
    blocks=np.split(rows,np.where(np.diff(rows)>6)[0]+1); rb=max(blocks,key=len)
    if len(rb)<6: return None
    ra,rz=rb.min(),rb.max(); cols=np.where(cand[ra:rz+1].sum(axis=0)>0)[0]
    groups=np.split(cols,np.where(np.diff(cols)>40)[0]+1); best=None
    for gg in groups:
        a,bb=gg.min(),gg.max()
        ok=(a<w*0.7 and bb>w*0.3) if center else True
        if bb-a>14 and ok and (best is None or bb-a>best[1]-best[0]): best=(a,bb)
    if best is None or (rz-ra)>130 or (rz-ra)<12: return None
    a,bb=best; return (max(0,a-12),y0+max(0,ra-10),min(w,bb+12),y0+rz+12)
def red_rect(img):
    h,w=img.shape[:2]; y0,y1=int(h*0.15),int(h*0.50); band=img[y0:y1]
    b,g,r=[band[:,:,k].astype(int) for k in range(3)]
    m=((r>150)&(g<80)&(b<80)&(r-g>100)).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((5,5),np.uint8)))
    best=None
    for i in range(1,n):
        x,y,ww,hh,a=st[i]
        if a>400 and (best is None or a>best[4]): best=(x,y,ww,hh,a)
    if best is None: return None
    x,y,ww,hh,a=best; return (max(0,x-14),y0+max(0,y-14),min(w,x+ww+14),y0+y+hh+14)
def union(a,b):
    if a is None: return b
    if b is None: return a
    return (min(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),max(a[3],b[3]))
WM_L=(0,int(1216*0.445),int(684*0.28),int(1216*0.56)); WM_R=(int(684*0.77),int(1216*0.735),684,int(1216*0.86))
TOPWIN=[(0.0,2.2),(5.8,14.0),(22.9,26.6)]
def lama_rect_groups(img,rects):
    # junta retângulos que cabem num quadrado de 684 e roda o LaMa por grupo
    rects=sorted(rects,key=lambda r:r[1]); groups=[]
    for r in rects:
        if groups and max(g[3] for g in groups[-1]+[r])-min(g[1] for g in groups[-1]+[r])<640: groups[-1].append(r)
        else: groups.append([r])
    h,w=img.shape[:2]; out=img
    for gr in groups:
        m=np.zeros((h,w),np.uint8)
        for x0,y0,x1,y1 in gr: m[max(0,y0):y1,max(0,x0):x1]=255
        ys=np.where(m.any(axis=1))[0]; cy=int((ys.min()+ys.max())/2)
        yy0=int(np.clip(cy-w//2,0,h-w)); crop=out[yy0:yy0+w]; mc=m[yy0:yy0+w]
        x=cv2.resize(cv2.cvtColor(crop,cv2.COLOR_BGR2RGB),(512,512),interpolation=cv2.INTER_AREA).astype(np.float32)/255.
        mk=(cv2.resize(mc,(512,512),interpolation=cv2.INTER_NEAREST)>0).astype(np.float32); mk=cv2.dilate(mk,np.ones((5,5),np.uint8))
        o=L.S.run(None,{'image':(x*(1-mk[...,None])).transpose(2,0,1)[None],'mask':mk[None,None]})[0][0].transpose(1,2,0)
        o=cv2.cvtColor(np.clip(o,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR); o=cv2.resize(o,(w,w),interpolation=cv2.INTER_CUBIC)
        mb=cv2.resize(mk,(w,w),interpolation=cv2.INTER_NEAREST); a=np.maximum(cv2.GaussianBlur(mb,(0,0),1.5),mb)[...,None]
        out=out.copy(); out[yy0:yy0+w]=(o*a+crop*(1-a)).astype(np.uint8)
    return out
def clean_dir(d,t0,K=4):
    if os.path.exists(d+'/.ok'): return
    fs=sorted(glob.glob(d+'/*.jpg')); ims=[cv2.imread(p) for p in fs]
    CAP=[text_rect(im,0.655,0.79) for im in ims]
    TOP=[]
    for i,im in enumerate(ims):
        t=t0+i/30.
        r=None
        if any(a<=t<=b for a,b in TOPWIN):
            r=union(text_rect(im,0.22,0.44,center=False),red_rect(im) if t<2.4 else None)
        TOP.append(r)
    for i,(p,im) in enumerate(zip(fs,ims)):
        t=t0+i/30.; rects=[]
        rc=None; rt=None
        for j in range(max(0,i-K),min(len(ims),i+K+1)): rc=union(rc,CAP[j]); rt=union(rt,TOP[j])
        if rc: rects.append(rc)
        if rt: rects.append(rt)
        if t<5.05: rects.append(WM_L)
        if t>=4.75: rects.append(WM_R)
        if rects: cv2.imwrite(p,lama_rect_groups(im,rects),[cv2.IMWRITE_JPEG_QUALITY,93])
    open(d+'/.ok','w').write('1')
if __name__=='__main__':
    d,t0=sys.argv[1],float(sys.argv[2]); clean_dir(d,t0); print(os.path.basename(d),'ok')
