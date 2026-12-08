# limpeza fina: só o traço das letras/logo (máscara justa), LaMa em resolução nativa (janelas 512 sem reduzir)
import cv2, numpy as np, sys, os, glob
sys.path.insert(0,'/tmp/claude-0/-home-user-repositoryteste/03509a63-df58-5237-aac4-1e19e7fca250/scratchpad/aj')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('LAMA_THREADS','1')
import lama_clean as L
from limpa_hulk import text_rect, red_rect, union, WM_L
TOPWIN=[(0.0,2.2),(5.8,14.0),(22.9,26.6)]
def tight(img,rect,kind):
    x0,y0,x1,y1=[int(v) for v in rect]; h,w=img.shape[:2]; x0=max(0,x0); y0=max(0,y0); x1=min(w,x1); y1=min(h,y1)
    reg=img[y0:y1,x0:x1]; b,g,r=[reg[:,:,k].astype(int) for k in range(3)]
    lum=(0.3*r+0.59*g+0.11*b); sat=reg.max(axis=2).astype(int)-reg.min(axis=2).astype(int)
    if kind=='red': core=(r>140)&(g<90)&(b<90)&(r-g>80)
    else: core=((lum>185)&(sat<70))|((r>185)&(g>145)&(b<125)&(g>0.7*r))
    core=core.astype(np.uint8)
    dark=(lum<75).astype(np.uint8)
    edge=cv2.dilate(core,np.ones((7,7),np.uint8))&dark          # contorno/sombra colados nas letras
    m=cv2.dilate(core|edge,np.ones((5,5),np.uint8))
    full=np.zeros((h,w),np.uint8); full[y0:y1,x0:x1]=m*255; return full
def lama_native(img,m):
    h,w=img.shape[:2]; ys,xs=np.where(m>0)
    if len(ys)==0: return img
    out=img.copy()
    bx0,bx1,by0,by1=xs.min(),xs.max(),ys.min(),ys.max()
    wins=[]
    if bx1-bx0<=480: wins=[int(np.clip((bx0+bx1)//2-256,0,w-512))]
    else: wins=[0,w-512]
    for wx in wins:
        cy=(by0+by1)//2; wy=int(np.clip(cy-256,0,h-512))
        crop=out[wy:wy+512,wx:wx+512]; mc=(m[wy:wy+512,wx:wx+512]>0).astype(np.float32)
        if mc.sum()==0: continue
        x=cv2.cvtColor(crop,cv2.COLOR_BGR2RGB).astype(np.float32)/255.
        o=L.S.run(None,{'image':(x*(1-mc[...,None])).transpose(2,0,1)[None],'mask':mc[None,None]})[0][0].transpose(1,2,0)
        o=cv2.cvtColor(np.clip(o,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR)
        a=np.maximum(cv2.GaussianBlur(mc,(0,0),1.0),mc)[...,None]
        out[wy:wy+512,wx:wx+512]=(o*a+crop*(1-a)).astype(np.uint8)
    return out
def clean_dir(d,t0,K=3):
    if os.path.exists(d+'/.ok'): return
    fs=sorted(glob.glob(d+'/*.jpg')); ims=[cv2.imread(p) for p in fs]
    TOP=[];RED=[]
    for i,im in enumerate(ims):
        t=t0+i/30.; inwin=any(a<=t<=b for a,b in TOPWIN)
        TOP.append(text_rect(im,0.22,0.44,center=False) if inwin else None)
        RED.append(red_rect(im) if t<2.4 else None)
    for i,(p,im) in enumerate(zip(fs,ims)):
        t=t0+i/30.; h,w=im.shape[:2]; m=np.zeros((h,w),np.uint8)
        for j in range(max(0,i-K),min(len(ims),i+K+1)):
            if TOP[j]: m|=tight(ims[j],TOP[j],'text')
            if RED[j]: m|=tight(ims[j],RED[j],'red')
        if t<5.05: m[550:668,4:132]=255   # marca d'água do TikTok (caixa medida: x 12-121, y 558-658)
        if m.any(): cv2.imwrite(p,lama_native(im,m),[cv2.IMWRITE_JPEG_QUALITY,95])
    open(d+'/.ok','w').write('1')
if __name__=='__main__':
    d,t0=sys.argv[1],float(sys.argv[2]); clean_dir(d,t0); print(os.path.basename(d),'ok')
