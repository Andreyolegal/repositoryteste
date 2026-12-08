import json,sys,numpy as np
from faster_whisper import WhisperModel
src=sys.argv[1]; out=sys.argv[2]
m=WhisperModel('small',device='cpu',compute_type='int8')
a=np.fromfile(src,dtype=np.float32)
segs,_=m.transcribe(a,language='pt',word_timestamps=True,condition_on_previous_text=False,initial_prompt='GTA seis, garoto, hotel, Fire Stick, Rockstar, Telegram, hacker, chat interno, fórum, milhões de dólares, juiz, detido, trailer, MrBeast, views, curiosidades')
res=[]
for s in segs:
    res.append({'ini':s.start,'fim':s.end,'texto':s.text.strip(),'palavras':[{'w':w.word.strip(),'ini':w.start,'fim':w.end} for w in s.words]})
    print(f"{s.start:6.2f}-{s.end:6.2f} {s.text.strip()}",flush=True)
json.dump(res,open(out,'w'),ensure_ascii=False)
