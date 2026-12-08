import subprocess, json, wave, os
M=os.environ.get('PIPER_VOZ','/tmp/claude-0/-home-user-repositoryteste/03509a63-df58-5237-aac4-1e19e7fca250/scratchpad/tts/pt_BR-faber-medium.onnx')
# (texto da legenda, texto falado pela voz)
frases=[("Esse garoto vazou o GTA 6 usando a TV de um quarto de hotel.","Esse garoto vazou o gê tê á seis usando a TV de um quarto de hotel."),
("E 4 dias depois do jogo lançar, ele pegou 7 anos de prisão... e saiu no mesmo dia.","E quatro dias depois do jogo lançar, ele pegou sete anos de prisão... e saiu no mesmo dia."),
("Setembro de 2022. Ele tinha 17 anos e já respondia na justiça por outros ataques hacker.","Setembro de dois mil e vinte e dois. Ele tinha dezessete anos e já respondia na justiça por outros ataques ráquer."),
("Por isso, a polícia colocou ele num hotel, sem o computador dele.","Por isso, a polícia colocou ele num hotel, sem o computador dele."),
("Mesmo assim, ele ligou um Fire Stick na TV do quarto, comprou um celular, um teclado e um mouse...","Mesmo assim, ele ligou um Fáier Stíque na TV do quarto, comprou um celular, um teclado e um máuse..."),
("e invadiu a Rockstar.","e invadiu a Róquistar."),
("Aí escreveu no chat interno da empresa:","Aí escreveu no chat interno da empresa:"),
("\"Se a Rockstar não falar comigo no Telegram em 24 horas, eu começo a vazar o código do jogo.\"","Se a Róquistar não falar comigo no Telegram em vinte e quatro horas, eu começo a vazar o código do jogo."),
("E não parou aí: postou 90 vídeos do GTA 6 num fórum.","E não parou aí: postou noventa vídeos do gê tê á seis num fórum."),
("A Rockstar disse que o ataque custou 5 milhões de dólares e milhares de horas de trabalho.","A Róquistar disse que o ataque custou cinco milhões de dólares e milhares de horas de trabalho."),
("Em 2023, a justiça mandou ele ficar detido, sem data pra sair.","Em dois mil e vinte e três, a justiça mandou ele ficar detido, sem data pra sair."),
("Agora, ele confessou tudo e, em novembro, pegou 7 anos.","Agora, ele confessou tudo e, em novembro, pegou sete anos."),
("Só que o juiz contou o tempo que ele já tinha ficado detido... e ele saiu no mesmo dia.","Só que o juiz contou o tempo que ele já tinha ficado detido... e ele saiu no mesmo dia."),
("Mas o juiz avisou: se aprontar de novo, volta pra cadeia.","Mas o juiz avisou: se aprontar de novo, volta pra cadeia."),
("E o primeiro trailer? Também vazou, um dia antes da estreia.","E o primeiro trêiler? Também vazou, um dia antes da estreia."),
("Mesmo assim, bateu o recorde do MrBeast: uns 90 milhões de views em 24 horas.","Mesmo assim, bateu o recorde do Míster Bíst: uns noventa milhões de views em vinte e quatro horas."),
("Comenta: 7 anos foi pouco ou muito? E segue pra mais curiosidades do GTA 6!","Comenta: sete anos foi pouco ou muito? E segue pra mais curiosidades do gê tê á seis!")]
pausa={1:0.35,5:0.3,7:0.35,9:0.25,13:0.35,15:0.25}
gap=0.12; t=0; segs=[]; parts=[]
for i,(leg,fal) in enumerate(frases):
    fn=f'p{i:02d}.wav'
    subprocess.run(['piper','-m',M,'--length-scale','0.86','--sentence-silence','0','-f',fn],input=fal.encode(),check=True,capture_output=True)
    w=wave.open(fn); d=w.getnframes()/w.getframerate(); sr=w.getframerate(); w.close()
    segs.append({'i':i,'legenda':leg,'ini':round(t,3),'fim':round(t+d,3)}); parts.append(fn)
    g=gap+pausa.get(i,0); t+=d+g
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i',f'anullsrc=r={sr}:cl=mono','-t',str(g),f's{i:02d}.wav'],check=True); parts.append(f's{i:02d}.wav')
open('lista.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','lista.txt','-af','highpass=f=80,equalizer=f=3000:t=q:w=1:g=2,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.5:LRA=7','-ar','48000','narracao.wav'],check=True)
json.dump(segs,open('segmentos.json','w'),ensure_ascii=False,indent=1)
open('../texto.txt','w').write(' '.join(l for l,_ in frases))
print(round(t,2),'s')
for s in segs: print(f"{s['i']:2d} {s['ini']:6.2f}-{s['fim']:6.2f} {s['legenda']}")
