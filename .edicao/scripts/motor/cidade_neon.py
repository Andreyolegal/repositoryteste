# Motor do estilo "cidade neon" (1080x1920, 30 fps), em Python/PIL.
# Origem: scratchpad/v5/cena2.py (vídeo da Porsche, 25/11/2026), usado sem mudança em todos os vídeos até 04/12/2026.
# Só os caminhos mudaram. Cada vídeo lê este arquivo até a linha do 'roteiro visual' e dá exec (ver ../exemplo-corrida-yago/).
# As trocas de texto que um vídeo faz no motor antes do exec (src.replace) dependem do texto exato daqui: não reformatar.
import json, re, os, math, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H,FPS=1080,1920,30; SP=1.1
# Pasta de ferramentas (fontes). BASE é a pasta temporária dos primeiros vídeos: só é usada se ainda existir.
EDICAO=os.environ.get('EDICAO','/home/user/repositoryteste/.edicao')
BASE='/tmp/claude-0/-home-user-repositoryteste/03509a63-df58-5237-aac4-1e19e7fca250/scratchpad'
HF=os.environ.get('HF',BASE+'/hf/'); AN=EDICAO+'/fontes/Anton.ttf'; IB='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
IBK='/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
if not os.path.exists(IBK): IBK=IB
PINK=(255,46,170); CYAN=(70,200,255); WHITE=(255,255,255); DARK=(20,14,30); ORANGE=(255,150,60)
_FC={}
def F(p,s):
    k=(p,s)
    if k not in _FC: _FC[k]=ImageFont.truetype(p,s)
    return _FC[k]
def ease(x): x=max(0.,min(1.,x)); return 1-(1-x)**3
def eio(x): x=max(0.,min(1.,x)); return x*x*(3-2*x)
def back(x):
    x=max(0.,min(1.,x)); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
# ---------- palavras / legendas acumulando ----------
# legado do 1º vídeo: cada vídeo troca words, DUR, groups e KEY logo depois do exec
_LT=BASE+'/tts/eleven_transcricao.json'; _LV=BASE+'/insp/v4/voz.wav'
tr=json.load(open(_LT)) if os.path.exists(_LT) else []; words=[]
for si,sg in enumerate(tr):
    for p in sg['palavras']:
        if p['w']: words.append({'w':p['w'],'ini':p['ini']/SP,'fim':p['fim']/SP,'seg':si})
DUR=round(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',_LV]))+0.4,2) if os.path.exists(_LV) else 0.0
def norm(w): return re.sub(r'[^\wÀ-ú]','',w).lower()
def wt(token,after=0):
    for w in words:
        if w['ini']>=after and norm(w['w'])==token: return w['ini']
    return None
groups=[];cur=[]
for w in words:
    if cur and (len(cur)==4 or cur[-1]['seg']!=w['seg'] or cur[-1]['w'][-1] in '.,!?:' or len(' '.join(x['w'] for x in cur+[w]))>22): groups.append(cur);cur=[]
    cur.append(w)
groups.append(cur)
KEY={'absurdo','porsche','grátis','centavo','mesmo','15','muffins','queen','desconhecido','melhor','código','bom','rosa','extra','faixa','salva','sempre','capítulo','miami','notebook','cachorro','senhas','garagem','vacilar','foto','mapa','lúcia','anotações','lugar','fechou','contato','tela'}
def keyidx(g):
    ks=[j for j,w in enumerate(g) if norm(w['w']) in KEY]
    if ks: return ks[-1]
    ls=[j for j,w in enumerate(g) if len(norm(w['w']))>=6]
    return ls[-1] if ls else None
CAPF=F(IB,66); CAPC={}
def caption(gi,k):
    key=(gi,k)
    if key in CAPC: return CAPC[key]
    g=groups[gi]; ki=keyidx(g); im=Image.new('RGBA',(W,220),(0,0,0,0)); d=ImageDraw.Draw(im)
    ws=[x['w'] for x in g]; sp=d.textlength(' ',font=CAPF)
    tw=sum(d.textlength(w,font=CAPF) for w in ws)+sp*(len(ws)-1); x0=(W-tw)/2; y=70
    sh=Image.new('RGBA',im.size,(0,0,0,0)); sd=ImageDraw.Draw(sh); x=x0
    for j,w in enumerate(ws[:k+1]): sd.text((x,y+5),w,font=CAPF,fill=(0,0,0,230)); x+=sd.textlength(w,font=CAPF)+sp
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(7))); x=x0
    for j,w in enumerate(ws):
        ww=d.textlength(w,font=CAPF)
        if j<=k:
            col=PINK if j==ki else WHITE
            d.text((x,y),w,font=CAPF,fill=col,stroke_width=2,stroke_fill=(30,0,40))
            if j==ki: d.line((x,y+84,x+ww,y+84),fill=PINK,width=5)
        x+=ww+sp
    CAPC[key]=im; return im
def cap_at(t):
    for gi,g in enumerate(groups):
        if g[0]['ini']-0.02<=t<=g[-1]['fim']+0.2:
            k=0
            for j,w in enumerate(g):
                if t>=w['ini']-0.03: k=j
            return gi,k,t-g[k]['ini']
    return None
# ---------- cidade 3D vista de cima + torre em degraus ----------
BW,BHt=1500,3300; HZ=760; TCX=BW//2
def make_city():
    im=Image.new('RGB',(BW,BHt)); d=ImageDraw.Draw(im)
    for y in range(BHt):
        k=min(1,y/HZ); c=(int(30+70*k),int(8+10*k),int(60+50*k)) if y<HZ else (24,8,40)
        d.line((0,y,BW,y),fill=c)
    # brilho do horizonte (curvo)
    g=Image.new('RGBA',(BW,BHt),(0,0,0,0)); gd=ImageDraw.Draw(g)
    gd.ellipse((-900,HZ-90,BW+900,HZ+900),outline=(255,70,200,200),width=40); g=g.filter(ImageFilter.GaussianBlur(50)); im.paste(g,(0,0),g)
    rnd=random.Random(11); blds=[]
    for row in range(46):
        s=(row/45)**1.6; yb=int(HZ+20+s*(BHt-HZ-200))
        sc=0.15+1.35*s; n=int(14/ max(0.25,sc))+6
        for i in range(n):
            xc=rnd.uniform(-0.15,1.15)*BW; dx=xc-TCX
            yb2=yb+int(0.00018*dx*dx*(1-s)*1.2)   # curvatura do planeta
            if abs(dx)<190*sc and s>0.45: continue
            bw=rnd.uniform(40,110)*sc; bh=rnd.uniform(40,330)*sc; tp=bw*0.35
            blds.append((yb2,xc,bw,bh,tp,sc))
    blds.sort()
    for yb,xc,bw,bh,tp,sc in blds:
        x0=xc-bw/2; x1=xc+bw/2; yt=yb-bh
        shade=rnd.randint(30,60)
        d.polygon([(x0,yt),(x1,yt),(x1+tp*0.4,yt-tp),(x0+tp*0.4,yt-tp)],fill=(shade+40,20,shade+60))
        d.rectangle((x0,yt,x1,yb),fill=(shade,10,shade+25))
        d.polygon([(x1,yt),(x1+tp*0.4,yt-tp),(x1+tp*0.4,yb-tp),(x1,yb)],fill=(shade-12,6,shade+10))
        stepx=max(3,int(14*sc)); stepy=max(4,int(18*sc)); wsz=max(1,int(6*sc))
        for wy in range(int(yt+stepy*0.6),int(yb-2),stepy):
            for wx in range(int(x0+stepx*0.5),int(x1-2),stepx):
                if rnd.random()<0.33:
                    c=rnd.choice([(255,190,110),(255,120,210),(120,210,255),(255,230,170)])
                    d.rectangle((wx,wy,wx+wsz,wy+int(wsz*1.3)),fill=c)
        if rnd.random()<0.2: d.line((x0,yt,x1,yt),fill=(255,80,200),width=max(1,int(4*sc)))
    # névoa roxa
    fog=Image.new('RGBA',(BW,BHt),(0,0,0,0)); fd=ImageDraw.Draw(fog)
    for y in range(HZ-40,HZ+700,4): fd.line((0,y,BW,y),fill=(120,40,170,int(110*max(0,1-(y-HZ+40)/740))))
    im.paste(fog,(0,0),fog)
    # torre (degraus, 3 faces)
    d=ImageDraw.Draw(im); base=BHt-80; top=1650; tiers=[(330,560),(280,480),(240,420),(200,330),(160,230)]
    y=base
    for i,(w,h) in enumerate(tiers):
        yt=y-h; x0=TCX-w//2; x1=TCX+w//2; dep=w*0.22
        for yy in range(int(yt),int(y)):
            k=(yy-yt)/h; d.line((x0,yy,x1,yy),fill=(int(255-60*k),int(70-30*k),int(190-40*k)))
        for yy in range(int(yt),int(y),16): d.line((x0,yy,x1,yy),fill=(255,150,225),width=3)
        d.polygon([(x0,yt),(x1,yt),(x1-dep*0.3,yt-dep*0.5),(x0+dep*0.3,yt-dep*0.5)],fill=(255,150,220))
        y=yt-dep*0.5+6
    global TOP_Y; TOP_Y=int(y)
    d.rectangle((TCX-4,TOP_Y-60,TCX+4,TOP_Y),fill=(255,120,210))
    g=Image.new('RGBA',(BW,BHt),(0,0,0,0)); gd=ImageDraw.Draw(g); gd.rectangle((TCX-170,TOP_Y,TCX+170,base),outline=(255,70,200,180),width=30)
    g=g.filter(ImageFilter.GaussianBlur(35)); im.paste(g,(0,0),g)
    return im
TOP_Y=0; CITY=make_city()
STARS=[(random.Random(i).randint(0,W),random.Random(i+9).randint(0,700),random.Random(i+3).random()) for i in range(60)]
def city_view(t,zoom,dy=0,rot=0.0):
    # câmera: centro na torre; "zoom" aproxima; dy sobe/desce
    vw,vh=W/zoom,H/zoom; cx=TCX+30*math.sin(t*0.37)
    top=TOP_Y-1150/zoom+dy+30*math.sin(t*0.5)
    box=(int(cx-vw/2),int(top),int(cx+vw/2),int(top+vh))
    im=CITY.crop(box).resize((W,H),Image.BILINEAR)
    if abs(rot)>0.05: im=im.rotate(rot,resample=Image.BILINEAR,fillcolor=(24,8,40))
    d=ImageDraw.Draw(im)
    for x,y,s in STARS:
        a=int(140+110*math.sin(t*3+s*20)); d.point((x,y),fill=(a,a,255))
    # posição do topo da torre na tela
    ty=(TOP_Y-box[1])*H/(box[3]-box[1])
    return im,ty
# ---------- planeta / mapa ----------
def planet(t,tA,D,tpin,thumbs):
    u=t-tA; im=Image.new('RGB',(W,H),(14,6,30)); d=ImageDraw.Draw(im)
    z=1.25-0.25*ease(u/0.8)+0.08*ease((u-0.8)/D)
    R=int(1300*z); cx,cy=-300,1050
    d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=(34,12,62))
    for i in range(0,360,12):
        a=math.radians(i); d.line((cx,cy,cx+R*math.cos(a),cy+R*math.sin(a)),fill=(44,18,76),width=1)
    coast=[]
    for k in range(70):
        a=math.radians(-62+k*1.8); r=R*0.86+R*0.035*math.sin(k*0.33)+R*0.015*math.sin(k*1.05)
        coast.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
    gd.line(coast,fill=(60,110,255,255),width=22); gd.ellipse((cx-R,cy-R,cx+R,cy+R),outline=(255,60,200,200),width=30)
    im.paste(g.filter(ImageFilter.GaussianBlur(16)),(0,0),g.filter(ImageFilter.GaussianBlur(16))); d=ImageDraw.Draw(im)
    d.line(coast,fill=(150,180,255),width=4)
    rnd=random.Random(5)
    for k in range(0,70,7):
        px,py=coast[k]; px-=60
        for _ in range(26):
            a=rnd.uniform(0,6.28); r=rnd.uniform(0,70)*(0.6+0.4*math.sin(t*4+k))
            d.point((px+r*math.cos(a),py+r*math.sin(a)),fill=ORANGE)
    # miniaturas ao longo da costa
    for j,th in enumerate(thumbs):
        px,py=coast[8+j*9]; a=ease((u-0.4-j*0.12)/0.3)
        if a>0:
            tw=int(70*a); thh=int(100*a)
            if tw>4: im.paste(th.resize((tw,thh)),(int(px-tw/2-40),int(py-thh/2)))
    # rota laranja
    pts=[(330,1520),(300,1260),(500,1110),(430,850),(580,650)]
    L=sum(math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)); kk=ease((u-0.6)/(D*0.6))*L; acc=0; seg=[]
    for i in range(len(pts)-1):
        a,b=pts[i],pts[i+1]; s=math.dist(a,b)
        if acc>=kk: break
        r=min(1,(kk-acc)/s); seg.append((a,(a[0]+(b[0]-a[0])*r,a[1]+(b[1]-a[1])*r))); acc+=s
    g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
    for a,e in seg: gd.line((a,e),fill=ORANGE+(255,),width=26)
    g=g.filter(ImageFilter.GaussianBlur(12)); im.paste(g,(0,0),g); d=ImageDraw.Draw(im)
    for a,e in seg: d.line((a,e),fill=(255,225,170),width=6)
    ex,ey=pts[-1]
    d.ellipse((pts[0][0]-60,pts[0][1]-60,pts[0][0]+60,pts[0][1]+60),outline=(80,120,255),width=5)
    if t>=tpin:
        p=back((t-tpin)/0.4); r=int(36*p); d.ellipse((ex-r,ey-r,ex+r,ey+r),fill=PINK,outline=WHITE,width=5)
        pill(d,int(ex+40),int(ey-30),'● Garagem secreta',fs=36)
    pill(d,int(coast[50][0]-250),int(coast[50][1]),'● Vice City',fs=34)
    return im
# ---------- elementos ----------
def pill(d,x,y,txt,col=PINK,fs=36,fg=WHITE):
    f=F(IB,fs); b=d.textbbox((0,0),txt,font=f); w=b[2]-b[0]+44; h=b[3]-b[1]+26
    d.rounded_rectangle((x,y,x+w,y+h),radius=h//2,fill=col); d.text((x+22,y+13-b[1]),txt,font=f,fill=fg); return w,h
def rr_mask(w,h,r):
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=r,fill=255); return m
PHOTO={}
def photo(path):
    if path not in PHOTO: PHOTO[path]=Image.open(path).convert('RGB')
    return PHOTO[path]
def photo_card(path,w,h,fr):
    z,cx,cy=fr; im=photo(path); iw,ih=im.size
    sc=max(w/iw,h/ih)*z; nw,nh=int(iw*sc),int(ih*sc); im=im.resize((nw,nh))
    x=max(0,min(nw-w,int(nw*cx-w/2))); y=max(0,min(nh-h,int(nh*cy-h/2)))
    c=im.crop((x,y,x+w,y+h)).convert('RGBA'); c.putalpha(rr_mask(w,h,22))
    ImageDraw.Draw(c).rounded_rectangle((0,0,w-1,h-1),radius=22,outline=(255,210,240),width=6); return c
def white_card(w,h):
    c=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(c).rounded_rectangle((0,0,w-1,h-1),radius=26,fill=(250,247,252)); return c
def dark_card(w,h):
    c=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(c).rounded_rectangle((0,0,w-1,h-1),radius=22,fill=(32,30,38),outline=(255,90,200),width=5); return c
def title2(d,w,y,a,b,fs=90):
    f=F(IBK,fs); wa=d.textlength(a+' ',font=f); wb=d.textlength(b,font=f); x=(w-wa-wb)/2
    d.text((x,y),a,font=f,fill=DARK); d.text((x+wa,y),b,font=f,fill=PINK)
GLC={}
def glow(w,h):
    if (w,h) not in GLC:
        g=Image.new('RGBA',(w+140,h+140),(0,0,0,0)); ImageDraw.Draw(g).rounded_rectangle((70,70,70+w,70+h),radius=30,outline=(255,60,200,255),width=18)
        GLC[(w,h)]=g.filter(ImageFilter.GaussianBlur(20))
    return GLC[(w,h)]
def c_billboard(t,w,h):
    c=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,w-1,h-1),radius=18,fill=(40,16,60),outline=(255,90,200),width=8)
    im=photo(HF+'img0.png').resize((int(w*0.42),int(w*0.42*1.78))).crop((0,int(w*0.2),int(w*0.42),int(w*0.2)+h-60))
    c.paste(im,(30,30))
    d.text((int(w*0.5),60),'antes do',font=F(IB,40),fill=(255,200,240))
    d.text((int(w*0.5),95),'cap.',font=F(IBK,70),fill=WHITE)
    n='3' ; d.text((int(w*0.78),55),n,font=F(IBK,190),fill=WHITE)
    d.text((int(w*0.5),h-80),'● não vacila',font=F(IB,34),fill=PINK); return c
def c_notepad(t,w,h,T15):
    c=white_card(w,h); d=ImageDraw.Draw(c); title2(d,w,36,'PASSO','2')
    px,py,pw,ph=w//2-210,160,420,h-210
    d.rounded_rectangle((px,py,px+pw,py+ph),radius=14,fill=(250,232,190))
    for i in range(8): d.ellipse((px+28+i*50,py-14,px+50+i*50,py+8),outline=(110,110,120),width=5)
    for i in range(1,7): d.line((px+24,py+i*ph//7,px+pw-24,py+i*ph//7),fill=(220,195,150),width=3)
    if t>T15: d.text((w//2,py+ph//2),'15',font=F(AN,max(1,int(220*back((t-T15)/0.45)))),fill=PINK,anchor='mm')
    return c
def c_dog(t,w,h):
    c=white_card(w,h); d=ImageDraw.Draw(c); title2(d,w,36,'PASSO','3')
    fx,fy,fw,fh=w//2-220,160,440,h-280; d.rectangle((fx,fy,fx+fw,fy+fh),fill=(64,48,92))
    cx,cy=fx+fw//2,fy+fh//2+10; d.ellipse((cx-105,cy-105,cx+105,cy+105),fill=(205,145,95))
    d.ellipse((cx-145,cy-145,cx-58,cy-10),fill=(150,95,60)); d.ellipse((cx+58,cy-145,cx+145,cy-10),fill=(150,95,60))
    for ex in (-40,40): d.ellipse((cx+ex-14,cy-28,cx+ex+14,cy),fill=(25,18,18))
    d.ellipse((cx-19,cy+28,cx+19,cy+56),fill=(25,18,18))
    d.text((w//2,h-70),'Muffins',font=F(IBK,66),fill=PINK,anchor='mm'); return c
def c_senhas(t,w,h,times):
    c=white_card(w,h); d=ImageDraw.Draw(c); title2(d,w,40,'DIGITA','ISSO')
    for i,(txt,tt) in enumerate(zip(['Muffins','Queen','15'],times)):
        a=ease((t-tt)/0.22)
        if a<=0: continue
        y=200+i*118; x=110+int(-50*(1-a))
        d.ellipse((x,y,x+68,y+68),fill=PINK); d.text((x+34,y+34),str(i+1),font=F(IB,40),fill=WHITE,anchor='mm')
        d.text((x+100,y+34),txt,font=F(IB,58),fill=DARK,anchor='lm')
    return c
def c_phone(t,w,h,thl,tflash,t0):
    c=dark_card(w,h); d=ImageDraw.Draw(c)
    d.text((40,40),'Mensagens',font=F(IB,40),fill=WHITE); d.text((w-40,46),'contatos',font=F(IB,30),fill=(170,160,190),anchor='ra')
    nomes=['Boobie','Morgan','Mãe','Lori','Jason','Desconhecido','Tio','Dani','Rafa']
    sc=ease((t-t0)/max(0.1,thl-t0))*300
    for i,n in enumerate(nomes):
        y=int(170+i*100-sc)
        if y<130 or y>h-50: continue
        hl=(n=='Desconhecido' and t>=thl)
        if hl: d.rounded_rectangle((26,y-42,w-26,y+42),radius=16,fill=PINK)
        d.ellipse((50,y-30,110,y+30),fill=WHITE if hl else (90,85,110))
        d.text((135,y),n,font=F(IB,46),fill=WHITE,anchor='lm')
    if tflash<=t<tflash+0.25:
        o=Image.new('RGBA',c.size,(255,255,255,int(230*(1-(t-tflash)/0.25)))); m=rr_mask(w,h,22); o.putalpha(ImageChops.multiply(o.getchannel('A'),m)); c.alpha_composite(o)
    return c
def c_cta(t,w,h):
    c=white_card(w,h); d=ImageDraw.Draw(c); title2(d,w,50,'SALVA','ESSE')
    d.text((w//2,195),'antes de terminar o capítulo 3',font=F(IB,42),fill=(90,80,110),anchor='mm')
    bx=w//2; by=330; s=1+0.08*math.sin(t*8)
    d.polygon([(bx-58*s,by-68*s),(bx+58*s,by-68*s),(bx+58*s,by+78*s),(bx,by+40*s),(bx-58*s,by+78*s)],fill=PINK); return c
def fan(t,u,imgs,labels):
    # leque de fotos inclinadas passando de lado
    layer=Image.new('RGBA',(W,H),(0,0,0,0)); off=-u*520
    for j,(p,l) in enumerate(zip(imgs,labels)):
        x=int(120+j*300+off+W*0.6); a=ease((u-j*0.08)/0.3)
        if a<=0 or x<-300 or x>W+300: continue
        cw,ch=230,380; card=photo_card(p,cw,ch,(1.2,.5,.5))
        rot=[-12,8,-5,10,-9][j%5]
        cr=card.rotate(rot,expand=True,resample=Image.BICUBIC)
        y=int(560+40*math.sin(j*1.7)+(1-a)*200)
        layer.alpha_composite(cr,(x-cr.width//2,y-cr.height//2))
        dd=ImageDraw.Draw(layer); pill(dd,x-90,y+ch//2+10,l,col=WHITE,fg=DARK,fs=28)
    return layer
def callouts(d,cx,cy,cw,ch,t,t0,items):
    for j,(txt,side,yy,px,py) in enumerate(items):
        a=ease((t-t0-j*0.25)/0.3)
        if a<=0: continue
        ax=cx-cw//2+int(cw*px); ay=cy-ch//2+int(ch*py)
        bx=cx-cw//2-60 if side=='L' else cx+cw//2-120; by=cy-ch//2+int(ch*yy)
        d.ellipse((ax-9,ay-9,ax+9,ay+9),outline=PINK,width=4)
        ex=ax+(bx+(60 if side=='L' else 40)-ax)*a; ey=ay+(by+22-ay)*a
        d.line((ax,ay,ex,ey),fill=PINK,width=4)
        if a>0.8: pill(d,bx,by,txt,fs=32)
def mascot(t,x,y,s=1.0,ang=0):
    m=Image.new('RGBA',(220,220),(0,0,0,0)); d=ImageDraw.Draw(m)
    d.rounded_rectangle((40,60,180,170),radius=40,fill=(70,220,255))      # controle (gamepad) neon
    d.ellipse((20,100,90,190),fill=(70,220,255)); d.ellipse((130,100,200,190),fill=(70,220,255))
    d.ellipse((78,92,100,118),fill=DARK); d.ellipse((120,92,142,118),fill=DARK)
    bl=int(t*7)%9==0
    if bl: d.rectangle((78,103,100,107),fill=(70,220,255)); d.rectangle((120,103,142,107),fill=(70,220,255))
    d.arc((92,118,128,142),20,160,fill=DARK,width=5)
    d.ellipse((150,74,166,90),fill=PINK); d.ellipse((54,74,70,90),fill=(255,220,90))
    m=m.resize((int(220*s),int(220*s))).rotate(ang,expand=True,resample=Image.BICUBIC); return m,(int(x-m.width/2),int(y-m.height/2))
def streaks(t,u,D):
    l=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(l); rnd=random.Random(int(t*7))
    k=math.sin(math.pi*min(1,u/D))
    for _ in range(int(120*k)):
        x=rnd.randint(0,W); y=rnd.randint(-200,H); L=rnd.randint(150,600)
        c=rnd.choice([(255,90,200),(90,200,255),(255,200,90),(180,110,255),(255,255,255)])
        d.line((x,y,x+rnd.randint(-30,30),y+L),fill=c+(int(200*k),),width=rnd.randint(2,6))
    return l.filter(ImageFilter.GaussianBlur(2))
# ---------- roteiro visual ----------
# (cada vídeo escreve o seu: ver ../exemplo-corrida-yago/cena_corrida.py)
