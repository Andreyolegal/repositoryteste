# legendas do Reel dos ajustes: letras brancas/amarelas grossas com sombra escura, centralizadas
import cv2, numpy as np
def mask_of(img):
    h,w=img.shape[:2]; y0,y1=int(h*0.585),int(h*0.685)
    band=img[y0:y1].astype(int); b,g,r=band[:,:,0],band[:,:,1],band[:,:,2]
    mx=np.maximum(np.maximum(r,g),b); mn=np.minimum(np.minimum(r,g),b)
    wht=(mn>205)&(mx-mn<40)
    yel=(r>200)&(g>170)&(b<120)&(g>0.8*r)
    txt=(wht|yel).astype(np.uint8)
    lum=(0.3*r+0.59*g+0.11*b)
    dark=(lum<70).astype(np.uint8)
    # letra de legenda = pixel claro com sombra escura logo abaixo/à direita (até 6 px)
    near=cv2.dilate(dark,np.ones((7,7),np.uint8))
    sh=np.zeros_like(near); sh[:-4,:-4]=near[4:,4:]
    cap=(txt&(sh|near)).astype(bool)
    rows=np.where(cap.mean(axis=1)>0.02)[0]
    if len(rows)<8: return None
    ra,rb=max(0,rows.min()-3),min(cap.shape[0],rows.max()+4)
    cols=cap[ra:rb].sum(axis=0)>1; xs=np.where(cols)[0]
    if len(xs)<15: return None
    groups=np.split(xs,np.where(np.diff(xs)>30)[0]+1); best=None
    for gset in groups:
        a,bb=gset.min(),gset.max()
        if a<w*0.65 and bb>w*0.35 and (best is None or bb-a>best[1]-best[0]): best=(a,bb)
    if best is None: return None
    a,bb=best
    m=np.zeros(cap.shape,np.uint8)
    # dentro da caixa da legenda: limiar mais baixo (pega letras em fade/semitransparentes)
    sb=band[ra:rb,max(0,a-6):bb+7]; B,G,R=sb[:,:,0],sb[:,:,1],sb[:,:,2]
    smx=np.maximum(np.maximum(R,G),B); smn=np.minimum(np.minimum(R,G),B)
    loc=(R+G+B)/3; bg=cv2.blur(loc.astype(np.float32),(41,41))
    soft=((smn>135)&(smx-smn<50)&(loc>bg+25))|((R>150)&(G>120)&(B<120)&(G>0.75*R))
    m[ra:rb,max(0,a-6):bb+7]=((soft|txt[ra:rb,max(0,a-6):bb+7].astype(bool))*255).astype(np.uint8)
    m=cv2.dilate(m,np.ones((9,9),np.uint8))
    s2=np.zeros_like(m); s2[4:,4:]=m[:-4,:-4]; m=np.maximum(m,s2)
    full=np.zeros((h,w),np.uint8); full[y0:y1]=m; return full
