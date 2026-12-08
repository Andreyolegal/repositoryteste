# vídeo 3/3 "a corrida contra o Yago": edição cidade neon; gameplay do exemplo (@muriloczz), só a faixa nítida acima da legenda
import os, re, json, math, random, subprocess, sys, difflib
MOTOR=os.environ.get('MOTOR','/home/user/repositoryteste/.edicao/scripts/motor/cidade_neon.py')
src=open(MOTOR).read(); src=src[:src.index("# ---------- roteiro visual ----------")]
src=src.replace("cw,ch=230,380; card=photo_card(p,cw,ch,(1.2,.5,.5))","cw,ch=230,380; card=p").replace("'● Garagem secreta'","'● Little Cuba'")
_bx="    box=(int(cx-vw/2),int(top),int(cx+vw/2),int(top+vh))"; assert src.count(_bx)==1
src=src.replace(_bx,"    top=max(0.0,top)\n"+_bx)
exec(src)
from PIL import ImageFilter
HERE=os.path.dirname(os.path.abspath(__file__))
VOZ=os.environ.get('VOZ',HERE+'/voz/narracao.wav'); TRJ=os.environ.get('TRJ',HERE+'/voz/narr.json')
script=open(HERE+'/texto.txt').read().replace('...',' ').split()
def nz(w): return re.sub(r'[^\wÀ-ú]','',w).lower()
EXP={'para':['pra'],'salve':['salva'],'iago':['yago'],'trophels':['troféu'],'tangers':['strangers'],'seis':['6']}
tw=[]
for s_ in json.load(open(TRJ)):
    for p in s_['palavras']:
        if not p['w']: continue
        k=nz(p['w'])
        if k in EXP:
            ex=EXP[k]; d=(p['fim']-p['ini'])/len(ex)
            for j,e in enumerate(ex): tw.append({'w':e,'ini':p['ini']+j*d,'fim':p['ini']+(j+1)*d})
        else: tw.append(p)
sm=difflib.SequenceMatcher(a=[nz(w) for w in script],b=[nz(p['w']) for p in tw],autojunk=False)
T=[None]*len(script)
for a,b,n in sm.get_matching_blocks():
    for k in range(n): T[a+k]=(tw[b+k]['ini'],tw[b+k]['fim'])
known=[i for i,x in enumerate(T) if x]
for i in range(len(T)):
    if T[i] is None:
        p=max([k for k in known if k<i],default=None); q=min([k for k in known if k>i],default=None)
        t0=T[p][1] if p is not None else 0; t1=T[q][0] if q is not None else t0+0.4
        lo=p if p is not None else -1; hi=q if q is not None else len(T); f=(i-lo)/(hi-lo); T[i]=(t0+(t1-t0)*f,t0+(t1-t0)*f+0.25)
raw=[]; seg=0
for w,(a,b) in zip(script,T):
    raw.append({'w':w,'ini':a,'fim':b,'seg':seg})
    if w[-1] in '.?!:': seg+=1
words=[dict(x) for x in raw]
DUR=round(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',VOZ]))+3.2,2)
groups=[];cur=[]
for w in words:
    if cur and (len(cur)==4 or cur[-1]['seg']!=w['seg'] or cur[-1]['w'][-1] in '.,!?:' or len(' '.join(x['w'] for x in cur+[w]))>22): groups.append(cur);cur=[]
    cur.append(w)
groups.append(cur)
KEY.clear(); KEY.update({'corrida','dólares','yago','cuba','perder','bumper','3','carro','500','posição','jason','some','correr','lugar','capricha','freaks','ganhou','segredos'})
CAPC.clear()
def wt(token,after=0):
    for w in raw:
        if w['ini']>=after and nz(w['w'])==token: return w['ini']
    return None
# ---------- âncoras ----------
TE=wt('é'); TYAGO=wt('yago'); TCUBA=wt('cuba'); TSALVA=wt('salva'); TPRIM=wt('primeiro'); TBUMP=wt('bumper'); TCAP=wt('capítulo',TBUMP); TELE=wt('ele',TCAP)
TMELH=wt('melhorias'); T500=wt('500'); TA=wt('a',T500); TNAO=wt('não',TA); TAGORA=wt('agora'); TMSG=wt('mensagem',TAGORA); TE2=wt('é',TMSG); TCONTRA=wt('contra')
TSO=wt('só',TCONTRA); TAMP=wt('ampulheta'); TSOME=wt('some',TAMP); TENTAO=wt('então'); TO=wt('o',wt('correr')); TPRIMEIRO=wt('primeiro',TO); T3800=wt('dólares',TPRIMEIRO)
TQUANTO=wt('quanto'); TCAPRICHA=wt('capricha'); TE3=wt('e',TCAPRICHA); TFREAKS=wt('freaks'); TCOM=wt('comenta'); TPARTE=wt('parte',TCOM); TSEGUE=wt('segue',TCOM)
# ---------- gameplay: o reel, recortado só na área limpa de cada trecho ----------
FD='/tmp/claude-0/-home-user-repositoryteste/03509a63-df58-5237-aac4-1e19e7fca250/scratchpad/r14/fr'; NFR=len([f for f in os.listdir(FD) if f.endswith('.jpg')])
BOX={'C':(5,300,1075,1280)}   # faixa nítida da gameplay, acima da legenda do criador
CW,CH=864,792
def seq(sr,a,b): return [(sr,k) for k in range(int(round(a*30))+1,min(NFR,int(round(b*30)))+1)]
_FR={}
def frame_at(p):
    if p not in _FR:
        if len(_FR)>40: _FR.clear()
        sr,k=p; im=Image.open(f'{FD}/{k:05d}.jpg').convert('RGB').crop(BOX[sr]).resize((CW,CH),Image.LANCZOS)
        _FR[p]=im.filter(ImageFilter.UnsharpMask(radius=2,percent=50,threshold=2))
    return _FR[p]
def video_card(path):
    c=frame_at(path).convert('RGBA'); c.putalpha(rr_mask(CW,CH,22)); ImageDraw.Draw(c).rounded_rectangle((0,0,CW-1,CH-1),radius=22,outline=(255,210,240),width=6); return c
GREEN=(40,190,110); RED=(230,40,60); GRAY=(222,218,230); INK=(60,52,78); YEL=(255,215,60); CYAN2=(90,220,255)
# ---------- cards desenhados ----------
def photo_crop(t,box,w,h):
    im=Image.open(f'{FD}/{int(round(t*30))+1:05d}.jpg').convert('RGB').crop(box)
    iw,ih=im.size; s_=max(w/iw,h/ih); im=im.resize((int(iw*s_)+1,int(ih*s_)+1),Image.LANCZOS); x=(im.width-w)//2; y=(im.height-h)//2
    return im.crop((x,y,x+w,y+h))
_PH={}
def ph(key,t,box,w,h):
    if key not in _PH: _PH[key]=photo_crop(t,box,w,h)
    return _PH[key]
def estatua(d,cx,cy,s):
    G=(230,180,60); D=(170,120,30)
    d.ellipse((cx-s*0.32,cy-s*0.95,cx+s*0.32,cy-s*0.3),fill=G,outline=D,width=4)
    d.polygon([(cx-s*0.55,cy+s*0.25),(cx-s*0.3,cy-s*0.32),(cx+s*0.3,cy-s*0.32),(cx+s*0.55,cy+s*0.25)],fill=G,outline=D)
    d.rectangle((cx-s*0.7,cy+s*0.25,cx+s*0.7,cy+s*0.5),fill=D); d.rectangle((cx-s*0.85,cy+s*0.5,cx+s*0.85,cy+s*0.7),fill=G,outline=D,width=3)
PASSOS=['Faz a missão Bumper to Bumper','Espera a mensagem do Yago','Corre logo: tem ampulheta','1º lugar: US$ 3.800']
def c_passos(t,w,h,t0):
    c=white_card(w,h); d=ImageDraw.Draw(c); title2(d,w,34,'SALVA','ESSE VÍDEO',fs=64)
    d.text((w//2,118),'a corrida do Yago:',font=F(IB,36),fill=(110,100,130),anchor='mm')
    for j,txt in enumerate(PASSOS):
        tj=t0+0.3+j*0.45
        if t<tj: continue
        k=back(min(1,(t-tj)/0.3)); y=195+j*92
        r=int(30*k); d.ellipse((70-r,y-r,70+r,y+r),fill=PINK); d.text((70,y),str(j+1),font=F(IBK,max(10,int(34*k))),fill=WHITE,anchor='mm')
        d.text((124,y),txt,font=F(IB,max(10,int(40*k))),fill=DARK,anchor='lm')
    return c
def coin(d,x,y,r):
    d.ellipse((x-r,y-r,x+r,y+r),fill=(255,190,40),outline=(200,120,10),width=max(2,r//8)); d.text((x,y),'$',font=F(IBK,max(10,int(r*1.2))),fill=(170,100,0),anchor='mm')
def c_bumper(t,w,h,t0):
    c=white_card(w,h); d=ImageDraw.Draw(c); title2(d,w,30,'BUMPER','TO BUMPER',fs=60)
    for j,(tt,txt,col) in enumerate([(TMELH,'Melhorias do carro: o Yago paga',(60,52,78)),(T500,'+ US$ 500 no final',GREEN)]):
        if tt is None or t<tt-0.1: continue
        k=back(min(1,(t-tt+0.1)/0.3)); y=200+j*130
        d.rounded_rectangle((70,y-50,w-70,y+50),radius=50,fill=(250,240,248) if j==0 else (225,250,235),outline=PINK if j==0 else GREEN,width=5)
        d.text((w//2+30,y),txt,font=F(IBK,max(10,int(40*k))),fill=col,anchor='mm')
        if j==0:
            cx=120; d.line((cx-26,y+26,cx+20,y-20),fill=DARK,width=14); d.ellipse((cx+8,y-38,cx+40,y-6),outline=DARK,width=10)
        else: coin(d,120,y,32)
    return c
def c_msg(t,w,h,t0):
    c=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,w-1,h-1),radius=26,fill=(26,14,44),outline=(255,90,200),width=6)
    d.text((w//2,62),'ALGUNS DIAS DEPOIS...',font=F(IBK,44),fill=YEL,anchor='mm')
    px,py,pw,ph_=w//2-150,110,300,360; d.rounded_rectangle((px,py,px+pw,py+ph_),radius=36,fill=(20,20,26),outline=(200,200,215),width=6)
    d.rounded_rectangle((px+14,py+24,px+pw-14,py+ph_-24),radius=20,fill=(40,44,60))
    tm_=TMSG-0.9 if TMSG else None
    if tm_ and t<tm_:
        d.rounded_rectangle((px+20,py+70,px+150,py+130),radius=24,fill=(80,84,104))
        for j in range(3):
            yy=py+100-int(8*max(0,math.sin(t*9-j*0.9))); d.ellipse((px+42+j*34-9,yy-9,px+42+j*34+9,yy+9),fill=WHITE)
    if tm_ and t>=tm_:
        k=back(min(1,(t-tm_)/0.3)); bw=int((pw-40)*k)
        d.rounded_rectangle((px+20,py+70,px+20+bw,py+190),radius=18,fill=(70,200,120))
        if k>0.6:
            d.text((px+40,py+100),'YAGO',font=F(IBK,34),fill=WHITE,anchor='lm'); d.text((px+40,py+150),'nova mensagem',font=F(IB,28),fill=WHITE,anchor='lm')
    if TE2 and t>=TE2-0.2:
        k=back(min(1,(t-TE2+0.2)/0.3)); f=F(IBK,max(10,int(34*k))); txt='CORRIDA CONTRA O YAGO'; tw_=d.textlength(txt,font=f)
        d.rounded_rectangle((w//2-tw_/2-26,h-80,w//2+tw_/2+26,h-24),radius=28,fill=PINK); d.text((w//2,h-52),txt,font=f,fill=WHITE,anchor='mm')
    return c
def c_podio(t,w,h,t0):
    c=white_card(w,h); d=ImageDraw.Draw(c); title2(d,w,30,'O','PRÊMIO',fs=64)
    base=h-60
    for j,(pos,hh,x,col) in enumerate([('2º',150,w//2-230,(200,200,215)),('1º',230,w//2,(255,200,60)),('3º',100,w//2+230,(225,160,110))]):
        tj=t0+0.2+[0.3,0.6,0.0][j]
        if t<tj: continue
        k=ease(min(1,(t-tj)/0.35)); top=base-int(hh*k)
        d.rectangle((x-100,top,x+100,base),fill=col,outline=DARK,width=4); d.text((x,top+40),pos,font=F(IBK,52),fill=DARK,anchor='mm')
    if T3800 and t>=T3800-0.3:
        k=back(min(1,(t-T3800+0.3)/0.3)); f=F(AN,max(10,int(92*k)))
        d.text((w//2,base-300),'US$ 3.800',font=f,fill=GREEN,anchor='mm',stroke_width=3,stroke_fill=WHITE)
    return c
def c_trofeu(t,w,h,t0):
    c=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,w-1,h-1),radius=26,fill=(26,14,44),outline=(255,90,200),width=6)
    d.text((w//2,62),'TROFÉU',font=F(IBK,48),fill=YEL,anchor='mm')
    cx,cy=w//2,230; s_=1+0.05*math.sin(t*5); G=(255,200,60); D=(190,130,20)
    d.ellipse((cx-int(110*s_),cy-int(110*s_),cx+int(110*s_),cy+int(30*s_)),fill=G,outline=D,width=6)
    d.rectangle((cx-int(22*s_),cy+int(20*s_),cx+int(22*s_),cy+int(90*s_)),fill=G); d.rectangle((cx-int(80*s_),cy+int(90*s_),cx+int(80*s_),cy+int(120*s_)),fill=D)
    d.arc((cx-int(170*s_),cy-int(80*s_),cx-int(60*s_),cy+int(30*s_)),90,270,fill=G,width=14); d.arc((cx+int(60*s_),cy-int(80*s_),cx+int(170*s_),cy+int(30*s_)),270,90,fill=G,width=14)
    d.text((w//2,h-110),'STRANGERS & FREAKS',font=F(AN,74),fill=WHITE,anchor='mm')
    d.text((w//2,h-45),'as missões do Yago contam',font=F(IB,34),fill=(200,190,225),anchor='mm')
    return c
def c_prazo(t,w,h,t0):
    c=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,w-1,h-1),radius=26,fill=(26,14,44),outline=(255,90,200),width=6)
    d.text((w//2,70),'TEMPO LIMITADO',font=F(IBK,52),fill=YEL,anchor='mm')
    cx,cy=w//2,230; s_=80; ang=(t-t0)*1.6
    hg=Image.new('RGBA',(200,200),(0,0,0,0)); hd=ImageDraw.Draw(hg)
    hd.polygon([(30,20),(170,20),(100,100)],fill=(255,190,60)); hd.polygon([(100,100),(30,180),(170,180)],outline=(255,190,60),width=6)
    k=min(1,(t-t0)/3.5); hd.polygon([(100,180-int(60*k)),(100-int(60*k*0.85),180),(100+int(60*k*0.85),180)],fill=(255,190,60))
    hd.rectangle((20,10,180,22),fill=WHITE); hd.rectangle((20,178,180,190),fill=WHITE)
    hg=hg.rotate(8*math.sin(t*3),resample=Image.BICUBIC); c.alpha_composite(hg,(cx-100,cy-100)); d=ImageDraw.Draw(c)
    d.text((w//2,385),'SE O TEMPO ACABAR,',font=F(AN,70),fill=WHITE,anchor='mm'); d.text((w//2,470),'A CORRIDA SOME',font=F(AN,88),fill=PINK,anchor='mm',stroke_width=3,stroke_fill=WHITE)
    if TSOME and t>=TSOME:
        k=back(min(1,(t-TSOME)/0.3)); f=F(IBK,max(10,int(34*k))); txt='CORRE ASSIM QUE A MENSAGEM CHEGAR'; tw_=d.textlength(txt,font=f)
        d.rounded_rectangle((w//2-tw_/2-26,h-82,w//2+tw_/2+26,h-26),radius=28,fill=GREEN); d.text((w//2,h-54),txt,font=f,fill=WHITE,anchor='mm')
    return c
def c_cta_cor(t,w,h):
    c=white_card(w,h); d=ImageDraw.Draw(c); d.text((w//2,72),'COMENTA',font=F(IBK,78),fill=DARK,anchor='mm')
    sc=1+0.06*math.sin(t*8); d.text((w//2,180),'CORRIDA',font=F(IBK,int(104*sc)),fill=PINK,anchor='mm')
    d.text((w//2,272),'se você já ganhou do Yago',font=F(IB,38),fill=(90,80,110),anchor='mm')
    if TPARTE and t>=TPARTE:
        k=back(min(1,(t-TPARTE)/0.3)); f=F(IBK,max(10,int(32*k))); txt='FIM DA SÉRIE · SEGUE O PERFIL'; tw_=d.textlength(txt,font=f)
        d.rounded_rectangle((w//2-tw_/2-26,350,w//2+tw_/2+26,418),radius=34,fill=PINK); d.text((w//2,384),txt,font=f,fill=WHITE,anchor='mm')
    return c
# ---------- roteiro visual (trechos do exemplo) ----------
cenas=[ # (início, fim, tipo, trechos (corte, ini, fim), etiqueta)
 (0,TE,'video',[('C',57.5,58.73),('C',60.5,61.9),('C',53.5,54.2)],None),                         # 0 gancho: corrida noturna
 (TE,TSALVA,'video',[('C',62.0,62.9)],None),                                                   # 1 planeta -> o Yago
 (TSALVA,TPRIM,'passos',None,None),                                                            # 2 salva esse vídeo
 (TPRIM,TELE,'video',[('C',59.0,60.4),('C',13.0,13.9)],'Passo 1'),                              # 3 Bumper to Bumper
 (TELE,TA,'bumper',None,'Passo 1'),                                                            # 4 melhorias + US$ 500
 (TA,TAGORA,'video',[('C',36.0,36.73),('C',51.6,52.7)],'Passo 1'),                               # 5 essa não vale prêmio
 (TAGORA,TE2,'msg',None,'Passo 2'),                                                            # 6 a mensagem do Yago
 (TE2,TSO,'video',[('C',57.5,58.73),('C',62.0,62.9)],'Passo 2'),                               # 6b a corrida contra o Yago
 (TSO,TENTAO,'prazo',None,'Passo 2'),                                                          # 7 a ampulheta
 (TENTAO,TO,'video',[('C',60.5,61.9),('C',53.5,54.2)],'Passo 3'),                               # 8 vai correr
 (TO,TQUANTO,'podio',None,'Recompensa'),                                                       # 9 1º lugar: US$ 3.800
 (TQUANTO,TE3,'video',[('C',57.5,58.73),('C',13.0,13.9)],'Recompensa'),                          # 10 capricha
 (TE3,TCOM,'trofeu',None,'Bônus'),                                                             # 11 Strangers & Freaks
 (TCOM,DUR,'cta',None,None)]
PLAN=1
VL={i:[seq(*x) for x in c[3]] for i,c in enumerate(cenas) if c[2] in ('video','fan')}
def still(sr,t,w,h):
    im=frame_at((sr,int(round(t*30))+1)); iw,ih=im.size; cw=min(iw,int(ih*w/h)); ch=min(ih,int(iw*h/w))
    return im.crop(((iw-cw)//2,(ih-ch)//2,(iw+cw)//2,(ih+ch)//2)).resize((w,h),Image.LANCZOS)
THUMBS=[still(*x,70,100) for x in (('C',58.0),('C',61.0),('C',62.5),('C',53.8),('C',59.5))]
FANC=[]; FANL=[]; TFE=-1
starts=sorted(w['ini'] for w in words)
shots=[]
for ci,(A,B,tp,dt,tag) in enumerate(cenas):
    t=A; k=0
    while t<B-0.05:
        alvo=t+1.4
        if B-alvo<0.8: e=B
        else: e=min((s for s in starts if s>t+0.9),key=lambda s:abs(s-alvo),default=B); e=min(e,B)
        if B-e<0.6: e=B
        shots.append(dict(ci=ci,A=A,B=B,t0=t,t1=e,tp=tp,tag=tag,k=k)); t=e; k+=1
def shot_at(t):
    for i,s in enumerate(shots):
        if s['t0']<=t<s['t1']: return i,s
    return len(shots)-1,shots[-1]
def vwin(s):
    w0,w1=s['A'],s['B']
    if s['ci']==PLAN: w0=s['A']+2.8
    return w0,w1
CUR={}
def vstate(s,t):
    w0,w1=vwin(s); segs=VL[s['ci']]
    if t<w0 or t>=w1: return None
    tot=sum(len(x) for x in segs); fi=int((t-w0)/(w1-w0)*(tot-1)); acc=0
    for j,fl in enumerate(segs):
        if fi<acc+len(fl): CUR['j']=j; CUR['s0']=w0+acc/(tot-1)*(w1-w0); return fl[fi-acc],CUR['s0']
        acc+=len(fl)
    return segs[-1][-1],w0
PILLS=[(wt('dólares'),'Até US$ 3.800',0),(TPRIM,'Missão: Bumper to Bumper',3),(TCAP,'Capítulo 3',3),(TNAO,'Essa corrida não vale prêmio',5),
       (TCONTRA,'Corrida contra o Yago',7),(TENTAO,'Chegou a mensagem? Corre!',9),(TQUANTO,'Quanto pior, menor o prêmio',11),(TCAPRICHA,'Capricha!',11)]
def card_for(s,t):
    tp=s['tp']; ci=s['ci']
    if tp=='passos': return c_passos(t,860,600,s['A']),(860,600),s['A']
    if tp=='bumper': return c_bumper(t,860,520,s['A']),(860,520),s['A']
    if tp=='msg': return c_msg(t,860,600,s['A']),(860,600),s['A']
    if tp=='prazo': return c_prazo(t,860,620,s['A']),(860,620),s['A']
    if tp=='podio': return c_podio(t,860,620,s['A']),(860,620),s['A']
    if tp=='trofeu': return c_trofeu(t,860,560,s['A']),(860,560),s['A']
    if tp=='cta': return c_cta_cor(t,820,470),(820,470),s['A']
    vs=vstate(s,t)
    if vs is None: return None,(CW,CH),s['t0']
    path,seg0=vs; c=video_card(path); d=ImageDraw.Draw(c)
    at=[(tt,txt) for tt,txt,cc in PILLS if tt and cc==ci and t>=tt]
    if at: pill(d,26,CH-104,max(at)[1],fs=40 if len(max(at)[1])<28 else 34)
    return c,(CW,CH),seg0
def frame(fi):
    t=fi/FPS; i,s=shot_at(t); tl=t-s['t0']; first=(s['k']==0)
    dive=0
    if first and s['ci']>0: dive=max(0,1-tl/0.25)
    nxt=shots[i+1] if i+1<len(shots) else None
    if nxt and nxt['k']==0 and s['t1']-t<0.15: dive=max(dive,1-(s['t1']-t)/0.15)
    PLANETA=(s['ci']==PLAN and t<s['A']+2.8)
    if PLANETA: im=planet(t,s['A'],2.8,s['A']+1.2,THUMBS).convert('RGBA'); ty=H
    else: bg,ty=city_view(t,1.0+0.06*math.sin(t*0.3)+0.5*dive,dy=-120*dive,rot=2*math.sin(t*0.4)); im=bg.convert('RGBA')
    card,(cw,ch),seg0=card_for(s,t) if not PLANETA else (None,(CW,CH),0)
    if card is not None:
        ta=min(t-seg0, tl if first else 99)
        sc=back(ta/0.22) if ta<0.22 else 1.0
        bob=int(8*math.sin(t*2.2)); cy=(118+ch//2+bob) if ch>1000 else max(int(min(ty-70-ch/2,1180-ch/2))+bob,150+ch//2)
        rot=(1-ease(ta/0.3))*(-7 if s['k']%2 else 7) if ta<0.3 else 1.5*math.sin(t*1.1)
        d=ImageDraw.Draw(im); d.line((W//2,cy+ch//2,W//2,ty),fill=(255,110,210),width=6)
        if ta<0.14:
            q=Image.new('RGBA',(cw,ch),(0,0,0,0)); ImageDraw.Draw(q).rounded_rectangle((0,0,cw-1,ch-1),radius=22,fill=(255,70,170)); card=q
        gl=glow(cw,ch)
        if abs(sc-1)>0.002 or abs(rot)>0.05:
            gl=gl.resize((max(1,int(gl.width*sc)),max(1,int(gl.height*sc)))).rotate(rot,expand=True,resample=Image.BICUBIC)
            card=card.resize((max(1,int(cw*sc)),max(1,int(ch*sc)))).rotate(rot,expand=True,resample=Image.BICUBIC)
        im.alpha_composite(gl,(W//2-gl.width//2,cy-gl.height//2)); im.alpha_composite(card,(W//2-card.width//2,cy-card.height//2))
        d=ImageDraw.Draw(im)
        if s['tag'] and t-s['A']>0.2: pill(d,W//2-cw//2-16,cy-ch//2-30,s['tag'],fs=38)
    d=ImageDraw.Draw(im)
    for tm in [TSALVA,TAGORA,TCOM]:   # mascote passando
        if tm and tm-0.2<=t<tm+1.2:
            u=(t-tm+0.2)/1.4; x=-150+u*(W+300); y=900-500*u+120*math.sin(u*6)
            for k in range(6):
                uu=u-k*0.025; xx=-150+uu*(W+300); yy=900-500*uu+120*math.sin(uu*6)
                d.ellipse((xx-40+k*4,yy-40+k*4,xx+40-k*4,yy+40-k*4),fill=(255,90,200,int(140-20*k)))
            m,pos=mascot(t,x,y,0.9,-20+15*math.sin(t*9)); im.alpha_composite(m,pos)
    d=ImageDraw.Draw(im)
    for tc,dd in [(T500,1.4),(T3800,1.8)]:   # moedas nos prêmios
        if tc and tc<=t<tc+dd:
            u=t-tc; rc=random.Random(4)
            for _ in range(16):
                x=rc.randint(60,W-60); y=int(rc.randint(200,1300)+u*rc.uniform(-120,120)); s_=int(18+10*math.sin(u*9+x))
                d.ellipse((x-s_,y-s_,x+s_,y+s_),fill=(255,190,40),outline=(200,120,10),width=4); d.text((x,y),'$',font=F(IB,max(10,s_)),fill=(170,100,0),anchor='mm')
    for j in range(7):
        ph=(t*1.4+j*0.37)%1
        if ph<0.5:
            x=int((j*173+80)%W); y=int(250+(j*251)%900); r=int(20*math.sin(ph*math.pi*2))
            d.line((x-r,y,x+r,y),fill=WHITE,width=4); d.line((x,y-r,x,y+r),fill=WHITE,width=4)
    if dive>0: im.alpha_composite(streaks(t,dive,1.0))
    if t<2.8:   # título do gancho
        a=back(t/0.3)
        for layer in (0,1):
            L=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(L)
            for txt,y,sz,col in [('CORRIDA QUE SOME',1000,int(124*a),(255,255,255)),('NO GTA 6',1140,int(112*a),(255,215,60))]:
                if sz<10: continue
                if layer==0: ld.text((W//2,y),txt,font=F(AN,sz),fill=PINK+(255,),anchor='mm',stroke_width=16,stroke_fill=PINK+(255,))
                else: ld.text((W//2,y),txt,font=F(AN,sz),fill=col+(255,),anchor='mm',stroke_width=7,stroke_fill=(30,0,40,255))
            im.alpha_composite(L.filter(ImageFilter.GaussianBlur(16)) if layer==0 else L)
    ca=cap_at(t)
    if ca: gi,k,u=ca; im.alpha_composite(caption(gi,k),(0,1400-110))
    return im.convert('RGB')
if __name__=='__main__':
    a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','11','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for fi in range(a,b): p.stdin.write(frame(fi).tobytes())
    p.stdin.close(); p.wait()
