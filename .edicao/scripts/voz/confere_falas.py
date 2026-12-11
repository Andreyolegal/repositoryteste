# Confere cada fala do diálogo: o que o Whisper entende (sem prompt), as palavras incertas,
# pausa longa no meio da fala e som estranho depois da última palavra.
# Grava também o tempo de cada palavra (relativo ao início do fNN.wav) em <pasta>/palavras.json.
# uso: python3 -I confere_falas.py <falas.json> <pasta com fNN.wav> [--so 3,7]
import re, json, difflib, argparse, subprocess, os
import numpy as np
from faster_whisper import WhisperModel

ap = argparse.ArgumentParser(); ap.add_argument('falas'); ap.add_argument('pasta'); ap.add_argument('--so', default=None)
a = ap.parse_args()
cfg = json.load(open(a.falas, encoding='utf-8'))
so = {int(x) for x in a.so.split(',')} if a.so else None
m = WhisperModel('small', device='cpu', compute_type='int8')
arq_pal = f'{a.pasta}/palavras.json'
todas = json.load(open(arq_pal, encoding='utf-8')) if os.path.exists(arq_pal) else {}

def norm(t):
    t = t.lower().replace('-', ' ')
    t = re.sub(r'[^\wáàâãéêíóôõúç ]+', ' ', t)
    return t.split()

def dbfs(x, sr, hop=0.02):
    n = int(hop * sr); k = len(x) // n
    return 20 * np.log10(np.sqrt(np.mean(x[:k * n].reshape(k, n) ** 2, axis=1)) + 1e-9)

for f in cfg['falas']:
    if so and f['i'] not in so: continue
    nome = f"{a.pasta}/f{f['i']:02d}.wav"
    au = subprocess.run(['ffmpeg', '-v', 'error', '-i', nome, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                        capture_output=True, check=True).stdout
    au = np.frombuffer(au, dtype=np.float32); w, sr = au, 16000
    segs, _ = m.transcribe(au, language='pt', word_timestamps=True, condition_on_previous_text=False)
    pal = [x for s in segs for x in s.words]
    texto = ''.join(x.word for x in pal).strip()
    ref, hyp = norm(f['falado']), norm(texto)
    sm = difflib.SequenceMatcher(a=ref, b=hyp)
    trocas = [f'"{" ".join(ref[i1:i2])}" → "{" ".join(hyp[j1:j2])}"' for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal']
    duvida = [f'{x.word.strip()}({x.probability:.2f})' for x in pal if x.probability < 0.6]
    dur = len(w) / sr
    db = dbfs(w, sr)
    voz = np.where(db > -42)[0]
    pausas = []
    if voz.size:
        run = 0
        for k in range(voz[0], voz[-1] + 1):
            if db[k] <= -42: run += 1
            else:
                if run * 0.02 >= 0.45: pausas.append(f'{(k - run) * 0.02:.2f}–{k * 0.02:.2f} s')
                run = 0
    alerta = []
    if pal:
        fim = pal[-1].end
        cauda = db[int((fim + 0.3) / 0.02):]
        if cauda.size > 3 and cauda.max() > -36: alerta.append(f'som depois da última palavra ({fim:.2f} s de {dur:.2f} s)')
        fala = pal[-1].end - pal[0].start
        alerta.append(f'{len(hyp) / max(fala, 0.1):.1f} palavras/s')
    print(f"\nf{f['i']:02d} {f['quem']}  {dur:.1f} s  {sm.ratio() * 100:.0f}% igual  {' | '.join(alerta)}")
    print(f'  ouviu: {texto}')
    if trocas: print(f'  diferenças: {"; ".join(trocas)}')
    if duvida: print(f'  incertas: {" ".join(duvida)}')
    if pausas: print(f'  pausa longa: {", ".join(pausas)}')
    todas[str(f['i'])] = [{'p': x.word.strip(), 'ini': round(x.start, 3), 'fim': round(x.end, 3), 'prob': round(x.probability, 3)} for x in pal]
json.dump(todas, open(arq_pal, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
