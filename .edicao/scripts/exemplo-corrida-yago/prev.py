import os,sys
TS_ARG=sys.argv[1] if len(sys.argv)>1 else None
__file__=os.path.abspath('cena_corrida.py'); sys.argv=['x']
exec(open('cena_corrida.py').read().split("if __name__=='__main__':")[0])
print('DUR',DUR,'shots',len(shots))
for i,(A,B,tp,dt,tag) in enumerate(cenas):
    srcd=sum(b-a for _,a,b in dt) if dt else 0; w0=A+2.8 if i==PLAN else A
    print(i,tp,f'{A:6.2f}-{B:6.2f} dur={B-A:5.2f} src={srcd:5.2f} vel={(srcd/(B-w0)) if srcd and B>w0 else 0:4.2f}',tag or '')
ts=[float(x) for x in TS_ARG.split(',')] if TS_ARG else [0.5+1.25*i for i in range(int(DUR/1.25))]
ims=[frame(int(t*FPS)).resize((216,384)) for t in ts]
from PIL import ImageDraw
for t,im in zip(ts,ims): ImageDraw.Draw(im).text((6,4),'%.1f'%t,fill=(0,255,0))
cols=12; rows=(len(ims)+cols-1)//cols; sh=Image.new('RGB',(216*cols,384*rows))
for j,im in enumerate(ims): sh.paste(im,((j%cols)*216,(j//cols)*384))
sh.save('prev_vc.jpg',quality=85)
