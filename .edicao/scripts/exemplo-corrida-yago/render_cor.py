import subprocess, os, sys, wave, numpy as np
__file__=os.path.abspath('cena_corrida.py'); sys.argv=['x']
exec(open('cena_corrida.py').read().split("if __name__=='__main__':")[0])
N=int(round(DUR*FPS)); P=4; parts=[]; procs=[]
for k in range(P):
    a=N*k//P; b=N*(k+1)//P; out=f'pr{k}.mp4'; parts.append(out)
    if os.environ.get('SKIP')!='1': procs.append(subprocess.Popen(['python3','cena_corrida.py',str(a),str(b),out]))
for p in procs: p.wait()
open('parts_cor.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in parts))
# efeitos: clique do triângulo, brilho de joia, "plim" de revelação
SR=48000; sfx=np.zeros(int((DUR+1)*SR),np.float32)
def tone(t,f,d,v,dec=30):
    i=int(t*SR); tt=np.arange(int(d*SR))/SR; s=v*np.sin(2*np.pi*f*tt)*np.exp(-tt*dec); n=min(len(s),len(sfx)-i); sfx[i:i+n]+=s[:n]
if TMSG: tone(TMSG-0.9,1320,0.1,0.25,20); tone(TMSG-0.8,1760,0.12,0.2,20)
for tc in (T500,T3800):
    if tc:
        for j,f in enumerate((1568,2093,2637,3136)): tone(tc+j*0.07,f,0.35,0.10,9)
w=wave.open('sfx.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(sfx,-1,1)*32767).astype(np.int16).tobytes()); w.close()
cuts=[s['t1'] for s in shots[:-1]]
wh='+'.join(f"0.4*exp(-16*abs(t-{c:.2f}))*gt(t,{c-0.18:.2f})" for c in cuts)
ri=T3800; imp=T3800
fc=(f"aevalsrc='0.55*sin(2*PI*(45+80*exp(-mod(t,0.5)*30))*mod(t,0.5))*exp(-mod(t,0.5)*9)+0.12*sin(2*PI*49*t)*(0.5+0.5*sin(2*PI*1*t))':d={DUR}:s=48000[k];"
    f"anoisesrc=c=white:d={DUR}:a=0.4,highpass=f=7000,volume='0.3*exp(-mod(t+0.25,0.5)*40)':eval=frame[hh];"
    f"[k][hh]amix=inputs=2:normalize=0,volume=0.30[mus];"
    f"anoisesrc=c=pink:d={DUR}:a=0.6,bandpass=f=2500:w=3000,volume='{wh}':eval=frame,volume=0.4[w];"
    f"anoisesrc=c=white:d={DUR}:a=0.5,highpass=f=1200,volume='if(between(t,{ri-2:.2f},{ri:.2f}),((t-{ri-2:.2f})/2)^2,0)':eval=frame,volume=0.5[r];"
    f"aevalsrc='if(gt(t,{imp:.2f}),0.9*sin(2*PI*42*(t-{imp:.2f}))*exp(-(t-{imp:.2f})*4),0)':d={DUR}:s=48000[imp];"
    f"[1:a]aresample=48000,apad=whole_dur={DUR}[vp];[vp]asplit=2[va][vs];[mus][vs]sidechaincompress=threshold=0.05:ratio=6:attack=5:release=250[md];"
    f"[2:a]aresample=48000,apad=whole_dur={DUR}[gx];"
    f"[va][md][w][r][imp][gx]amix=inputs=6:normalize=0:duration=longest,volume=1.0dB,alimiter=limit=0.92:level=disabled,afade=t=out:st={DUR-0.8:.2f}:d=0.8[a]")
Q4K=os.environ.get('K4','0')=='1'; OUT=os.environ.get('OUT','cor_pre.mp4')
fc=fc+(";[0:v]scale=2160:3840:flags=lanczos,cas=0.35,format=yuv420p[v]" if Q4K else ";[0:v]format=yuv420p[v]")
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','parts_cor.txt','-i',VOZ,'-i','sfx.wav','-filter_complex',fc,
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','medium']+(['-crf','18','-maxrate',os.environ.get('MAXR','11M'),'-bufsize','18M','-profile:v','high','-level','5.1'] if Q4K else ['-crf','20'])+[
 '-c:a','aac','-b:a','192k','-t',str(DUR),'-movflags','+faststart',OUT],check=True)
print('ok',len(shots),DUR)
