# apaga a legenda queimada recriando o fundo com o LaMa (IA de inpainting), sem borrão
import cv2, numpy as np, sys, os, glob
import onnxruntime as ort
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from limpa_aj import mask_of
so=ort.SessionOptions(); so.intra_op_num_threads=int(os.environ.get('LAMA_THREADS','2'))
S=ort.InferenceSession(os.environ.get('LAMA_ONNX','/tmp/claude-0/-home-user-repositoryteste/03509a63-df58-5237-aac4-1e19e7fca250/scratchpad/lama/lama.onnx'),so,providers=['CPUExecutionProvider'])
def lama(img,mask):
    h,w=img.shape[:2]; cy=int(h*0.635); half=w//2
    y0=max(0,cy-half); y1=min(h,y0+w); y0=y1-w
    crop=img[y0:y1]; mc=mask[y0:y1]
    x=cv2.resize(cv2.cvtColor(crop,cv2.COLOR_BGR2RGB),(512,512),interpolation=cv2.INTER_AREA).astype(np.float32)/255.
    m=(cv2.resize(mc,(512,512),interpolation=cv2.INTER_NEAREST)>0).astype(np.float32)
    m=cv2.dilate(m,np.ones((5,5),np.uint8)); x=x*(1-m[...,None])
    out=S.run(None,{'image':x.transpose(2,0,1)[None],'mask':m[None,None]})[0][0].transpose(1,2,0)
    out=cv2.cvtColor(np.clip(out,0,255).astype(np.uint8),cv2.COLOR_RGB2BGR)
    out=cv2.resize(out,(w,w),interpolation=cv2.INTER_CUBIC)
    mb=cv2.resize(m,(w,w),interpolation=cv2.INTER_NEAREST); a=cv2.GaussianBlur(mb.astype(np.float32),(0,0),1.5); a=np.maximum(a,mb.astype(np.float32))[...,None]
    res=img.copy(); res[y0:y1]=(out*a+crop*(1-a)).astype(np.uint8); return res
def clean_dir(d):
    if os.path.exists(d+'/.ok'): return
    for p in sorted(glob.glob(d+'/*.jpg')):
        im=cv2.imread(p); m=mask_of(im)
        if m is None: continue
        cv2.imwrite(p,lama(im,m),[cv2.IMWRITE_JPEG_QUALITY,93])
    open(d+'/.ok','w').write('1')
if __name__=='__main__':
    for d in sys.argv[1:]: clean_dir(d); print(os.path.basename(d),'ok')
