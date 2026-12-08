# encontra a faixa nítida (sem as barras borradas do vídeo original) de cada trecho
import cv2, numpy as np, os
REF='/root/.claude/uploads/03509a63-df58-5237-aac4-1e19e7fca250/2b7a7926-v1c025g50000dc31e6nog65ib7blvvpg.mp4'
def faixa(a,b,n=6):
    acc=np.zeros(1216)
    cap=cv2.VideoCapture(REF)
    for t in np.linspace(a+0.1,b-0.1,n):
        cap.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,fr=cap.read()
        if not ok: continue
        fr=cv2.resize(fr,(684,1216)); g=cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY).astype(np.float32)
        lap=np.abs(cv2.Laplacian(g,cv2.CV_32F)); acc+=lap.mean(axis=1)
    acc=np.convolve(acc,np.ones(15)/15,'same'); thr=0.35*np.percentile(acc,90)
    ys=np.where(acc>thr)[0]; bl=np.split(ys,np.where(np.diff(ys)>25)[0]+1); b0=max(bl,key=len)
    y0,y1=int(b0.min()),int(b0.max())
    return max(0,y0+6),min(1216,y1-6)
if __name__=='__main__':
    for a,b in [(0.0,3.6),(3.7,5.9),(6.0,13.8),(13.9,15.6),(15.7,17.8),(18.0,20.7),(20.8,22.2),(22.3,23.1),(23.2,27.0),(27.0,30.2),(30.3,38.0),(38.0,43.0),(46.0,51.5),(52.0,54.2),(54.3,58.0),(58.2,59.0),(59.0,61.9)]:
        print((a,b),faixa(a,b))
