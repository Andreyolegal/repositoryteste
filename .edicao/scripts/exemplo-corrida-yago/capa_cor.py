import sys,os,math; __file__=os.path.abspath('cena_corrida.py'); sys.argv=['x']
exec(open('cena_corrida.py').read().split("if __name__=='__main__':")[0])
from PIL import ImageEnhance
RED=(235,30,45); YEL=(255,215,60)
bg,ty=city_view(12.0,1.0); im=bg.convert('RGBA')
# quadro principal: a corrida noturna, com o carro rival em chamas circulado
x0,y0,x1,y1=BOX['C']; p=Image.open(f'{FD}/{1741:05d}.jpg').convert('RGB').crop((x0,y0,x1,y1))
p=p.point(lambda v:int(255*(v/255)**0.95)); p=ImageEnhance.Contrast(p).enhance(1.12); p=ImageEnhance.Color(p).enhance(1.2)
cw,ch=950,870; p=p.resize((cw,ch),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=2))
card=p.convert('RGBA'); dc=ImageDraw.Draw(card)
bx,by=int(os.environ.get('BX','238')),int(os.environ.get('BY','622'))
for (ex,wd) in [(0,12),(8,6)]: dc.ellipse((bx-150+ex,by-118+ex,bx+150-ex,by+118-ex),outline=RED+(255,),width=wd)
card.putalpha(rr_mask(cw,ch,26)); ImageDraw.Draw(card).rounded_rectangle((0,0,cw-1,ch-1),radius=26,outline=(255,120,200),width=8)
cy=1060; gl=glow(cw,ch); im.alpha_composite(gl,(W//2-gl.width//2,cy-gl.height//2))
rot=-2.0; cr=card.rotate(rot,expand=True,resample=Image.BICUBIC); im.alpha_composite(cr,(W//2-cr.width//2,cy-cr.height//2))
def to_screen(x,y):
    a=math.radians(rot); cx0,cy0=x-cw/2,y-ch/2
    return W//2+cx0*math.cos(a)+cy0*math.sin(a), cy-cx0*math.sin(a)+cy0*math.cos(a)
def headline(txt,y,size,col,glowc=PINK,maxw=1000):
    while ImageDraw.Draw(im).textlength(txt,font=F(AN,size))>maxw: size-=2
    f=F(AN,size); L=Image.new('RGBA',(W,H),(0,0,0,0))
    ImageDraw.Draw(L).text((W//2,y),txt,font=f,fill=glowc+(255,),anchor='mm',stroke_width=18,stroke_fill=glowc+(255,))
    im.alpha_composite(L.filter(ImageFilter.GaussianBlur(22)))
    ImageDraw.Draw(im).text((W//2,y),txt,font=f,fill=col,anchor='mm',stroke_width=10,stroke_fill=(30,0,40))
headline('ESSA CORRIDA SOME...',372,130,(255,255,255))
headline('E LEVA US$ 3.800 JUNTO',528,120,YEL,glowc=(255,90,0))
# seta vermelha do título até o carro
sx,sy=to_screen(bx-70,by-104)
L=Image.new('RGBA',(W,H),(0,0,0,0)); dl=ImageDraw.Draw(L)
pts=[(190,592),(150,700),(int(sx)-70,int(sy)-80),(int(sx)-12,int(sy)-14)]
for w_,col in ((34,(20,0,10,255)),(22,RED+(255,))): dl.line(pts,fill=col,width=w_,joint='curve')
ex,ey=pts[-1]; px,py=pts[-2]; ang=math.atan2(ey-py,ex-px); s=58
tri=[(ex+math.cos(ang)*s*0.6,ey+math.sin(ang)*s*0.6),(ex+math.cos(ang+2.5)*s,ey+math.sin(ang+2.5)*s),(ex+math.cos(ang-2.5)*s,ey+math.sin(ang-2.5)*s)]
dl.polygon(tri,fill=RED+(255,),outline=(20,0,10,255),width=6); im.alpha_composite(L)
# detalhe redondo: a ampulheta (o marcador da corrida vem com ampulheta)
g=Image.new('RGBA',(290,290),(0,0,0,0)); mk=Image.new('L',(290,290),0); ImageDraw.Draw(mk).ellipse((0,0,289,289),fill=255)
bgc=Image.new('RGBA',(290,290),(26,14,44,255)); g.paste(bgc,(0,0),mk)
hg=Image.new('RGBA',(200,200),(0,0,0,0)); hd=ImageDraw.Draw(hg); AMB=(255,190,60)
hd.polygon([(30,20),(170,20),(100,100)],fill=AMB); hd.polygon([(100,100),(30,180),(170,180)],outline=AMB,width=6)
hd.polygon([(100,150),(100-26,180),(100+26,180)],fill=AMB); hd.line((100,100,100,150),fill=AMB,width=4)
hd.rectangle((20,8,180,22),fill=WHITE); hd.rectangle((20,178,180,192),fill=WHITE)
hg=hg.rotate(-10,resample=Image.BICUBIC,expand=False); g.alpha_composite(hg,(45,40))
ring=Image.new('RGBA',(320,320),(0,0,0,0)); ImageDraw.Draw(ring).ellipse((0,0,319,319),fill=YEL+(255,)); ring.alpha_composite(g,(15,15))
im.alpha_composite(ring,(30,1290))
d=ImageDraw.Draw(im)
def cpill(y,txt,col,fs,fg=WHITE,x=None):
    f=F(IB,fs); w=d.textlength(txt,font=f)+44; pill(d,int((W//2-w/2) if x is None else x),y,txt,col=col,fs=fs,fg=fg)
cpill(1478,'CORRIDA CONTRA O YAGO',YEL,42,fg=DARK,x=372)
cpill(1552,'Parte 3 · capítulo 3',PINK,36,x=372)
for x,y,r in [(985,300,24),(95,470,22),(1010,650,20)]:
    d.line((x-r,y,x+r,y),fill=WHITE,width=6); d.line((x,y-r,x,y+r),fill=WHITE,width=6)
out=im.convert('RGB'); out.save(os.environ.get('CAPA','/home/user/repositoryteste/capa_corridas_yago.png'))
prev=out.resize((540,960)); ig=out.crop((0,285,1080,1635)).resize((432,540)); tk=out.crop((0,240,1080,1680)).resize((405,540))
sheet=Image.new('RGB',(540+432+405+40,960),(20,20,20)); sheet.paste(prev,(0,0)); sheet.paste(ig,(560,0)); sheet.paste(tk,(560+432+20,0)); sheet.save('capa_grids.jpg')
print('ok')
