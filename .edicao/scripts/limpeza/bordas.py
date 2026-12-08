import cv2,numpy as np,json
REF='/root/.claude/uploads/03509a63-df58-5237-aac4-1e19e7fca250/2b7a7926-v1c025g50000dc31e6nog65ib7blvvpg.mp4'
cap=cv2.VideoCapture(REF); res=[]
i=0
while True:
    ok,f=cap.read()
    if not ok: break
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32)
    dy=np.abs(np.diff(cv2.GaussianBlur(g,(1,5),0),axis=0)); step=np.median(dy,axis=1)
    lap=np.abs(cv2.Laplacian(g,cv2.CV_32F)).mean(axis=1)
    tops=[int(r) for r in range(20,330) if step[r]>4.5]
    bots=[int(r) for r in range(600,1010) if step[r]>4.5]
    res.append(dict(i=i,t=i/30,tops=tops,bots=bots,lap=[round(float(x),1) for x in lap[::8]]))
    i+=1
json.dump(res,open('bordas.json','w'))
print(i)
