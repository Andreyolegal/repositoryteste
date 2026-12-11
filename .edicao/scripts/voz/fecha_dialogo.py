# Fecha o diálogo gerado pelo dialogo.py: corta a sobra de som depois da última palavra (às vezes o Chatterbox
# solta um chiado ou respiração no fim, junto do aviso "forcing EOS token"), nivela o volume das falas (as duas vozes no mesmo nível),
# aplica a velocidade de cada personagem (opcional), monta com as pausas, passa o filtro da narração
# (passa-alta 80 Hz, +2 dB em 3 kHz, compressor leve, loudnorm −14) e grava, na pasta da voz:
#   narracao.wav (48 kHz), segmentos.json (início e fim de cada fala) e narr.json (tempo de cada palavra,
#   com a grafia da legenda; palavra que o Whisper não pegou ganha tempo interpolado).
# Precisa do palavras.json do confere_falas.py (tempos do Whisper em cada fNN.wav).
# uso: <venv>/bin/python -I fecha_dialogo.py <falas.json> <pasta voz> [--tempo humilde=1.08,exibido=1.0]
import json, argparse, subprocess, difflib, re
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser(); ap.add_argument('falas'); ap.add_argument('pasta'); ap.add_argument('--tempo', default='')
a = ap.parse_args()
cfg = json.load(open(a.falas, encoding='utf-8'))
wh = json.load(open(f'{a.pasta}/palavras.json', encoding='utf-8'))
tempo = {k: float(v) for k, v in (x.split('=') for x in a.tempo.split(',') if x)}
SR, ALVO = 24000, -20.0  # ALVO: nível da fala ativa, em dBFS, antes do filtro final

def nivel(w):
    n = int(0.02 * SR); k = len(w) // n
    r = np.sqrt(np.mean(w[:k * n].reshape(k, n) ** 2, axis=1) + 1e-12)
    ativo = r[20 * np.log10(r) > 20 * np.log10(r.max()) - 30]
    return 20 * np.log10(np.sqrt(np.mean(ativo ** 2)))

def atempo(w, k):
    if abs(k - 1) < 1e-3: return w
    p = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={k}',
                        '-f', 'f32le', '-'], input=w.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(p.stdout, dtype=np.float32).copy()

def corta_cauda(w, fim):
    """Corta no primeiro trecho de 0,2 s em silêncio depois do fim da última palavra; fade de 40 ms."""
    nz = np.where(np.abs(w) > 1e-5)[0]; w = w[:nz[-1] + 1].copy()
    n = int(0.02 * SR); k = len(w) // n
    db = 20 * np.log10(np.sqrt(np.mean(w[:k * n].reshape(k, n) ** 2, axis=1)) + 1e-9)
    lim, run, antes = max(-38.0, db.max() - 30), 0, len(w) / SR  # a sobra fica perto de −40 dB
    for q in range(int(fim / 0.02), k):
        run = run + 1 if db[q] < lim else 0
        if run * 0.02 >= 0.2: w = w[:int(((q - run + 1) * 0.02 + 0.06) * SR)]; break
    f = min(int(0.04 * SR), len(w)); w[-f:] *= np.linspace(1, 0, f)
    return np.concatenate([w, np.zeros(int(0.05 * SR), dtype=np.float32)]), antes - len(w) / SR

def norm(t):
    t = re.sub(r'[^\wáàâãéêíóôõúç]+', '', t.lower())
    return {'doze': '12', 'dois': '2'}.get(t, t)

def alinha(legenda, ouvidas, dur):
    """Tempo de cada palavra da legenda (grafia do roteiro) a partir das palavras ouvidas pelo Whisper."""
    leg = legenda.split(); a_, b_ = [norm(x) for x in leg], [norm(x['p']) for x in ouvidas]
    t = [None] * len(leg)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a_, b=b_, autojunk=False).get_opcodes():
        if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
            for d in range(i2 - i1): t[i1 + d] = [ouvidas[j1 + d]['ini'], ouvidas[j1 + d]['fim']]
        elif op == 'replace':  # divide o trecho ouvido pelo tamanho das palavras
            ini, fim = ouvidas[j1]['ini'], ouvidas[j2 - 1]['fim']; tam = [max(len(a_[i]), 1) for i in range(i1, i2)]
            c = np.concatenate([[0], np.cumsum(tam)]) / sum(tam)
            for d in range(i2 - i1): t[i1 + d] = [ini + (fim - ini) * c[d], ini + (fim - ini) * c[d + 1]]
    conhecidos = [i for i, x in enumerate(t) if x]
    for i in range(len(leg)):  # palavra não ouvida: entre as vizinhas
        if t[i]: continue
        ant = max([j for j in conhecidos if j < i], default=None); pro = min([j for j in conhecidos if j > i], default=None)
        ini = t[ant][1] if ant is not None else 0.0; fim = t[pro][0] if pro is not None else dur
        faltam = [j for j in range(ant + 1 if ant is not None else 0, pro if pro is not None else len(leg))]
        p = faltam.index(i); passo = (fim - ini) / len(faltam)
        t[i] = [ini + passo * p, ini + passo * (p + 1)]
    for i in range(1, len(t)):  # nunca voltar no tempo
        t[i][0] = max(t[i][0], t[i - 1][0]); t[i][1] = max(t[i][1], t[i][0] + 0.02)
    return [(leg[i], min(t[i][0], dur), min(t[i][1], dur)) for i in range(len(leg))], sum(1 for x in t if x) - len(conhecidos)

pedacos, segs, narr, t, interp = [], [], [], 0.0, 0
for f in cfg['falas']:
    w, sr = sf.read(f"{a.pasta}/f{f['i']:02d}.wav", dtype='float32'); assert sr == SR
    ouv = wh[str(f['i'])]
    w, corte = corta_cauda(w, ouv[-1]['fim'] if ouv else len(w) / SR)
    if corte > 0.15: print(f"f{f['i']:02d}: cortei {corte:.1f} s de sobra no fim")
    k = tempo.get(f['quem'], 1.0)
    w = atempo(w, k)
    w = w * 10 ** ((ALVO - nivel(w)) / 20)
    if np.abs(w).max() > 0.95: w *= 0.95 / np.abs(w).max()
    dur = len(w) / SR
    segs.append({'i': f['i'], 'quem': f['quem'], 'legenda': f['legenda'], 'ini': round(t, 3), 'fim': round(t + dur, 3)})
    ouvidas = [{'p': x['p'], 'ini': x['ini'] / k, 'fim': x['fim'] / k} for x in ouv]
    pals, n = alinha(f['legenda'], ouvidas, dur); interp += n
    narr += [{'w': p, 'ini': round(t + i0, 3), 'fim': round(t + i1, 3), 'i': f['i'], 'quem': f['quem']} for p, i0, i1 in pals]
    g = cfg.get('gap', 0.15) + f.get('pausa', 0)
    pedacos += [w, np.zeros(int(g * SR), dtype=np.float32)]; t += dur + g
bruto = f'{a.pasta}/dialogo_nivelado.wav'
sf.write(bruto, np.concatenate(pedacos), SR)
FILTRO = 'highpass=f=80,equalizer=f=3000:t=q:w=1:g=2,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,'
LN = 'loudnorm=I=-14:TP=-1.5:LRA=7'
# loudnorm em duas passadas: a de uma passada só ficou em −15 LUFS por causa das pausas longas
med = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', bruto, '-af', FILTRO + LN + ':print_format=json', '-f', 'null', '-'],
                     capture_output=True, text=True, check=True).stderr
med = json.loads(med[med.rindex('{'):med.rindex('}') + 1])
LN += (f":measured_I={med['input_i']}:measured_TP={med['input_tp']}:measured_LRA={med['input_lra']}"
       f":measured_thresh={med['input_thresh']}:offset={med['target_offset']}:linear=true")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', bruto, '-af', FILTRO + LN, '-ar', '48000', f'{a.pasta}/narracao.wav'], check=True)
json.dump(segs, open(f'{a.pasta}/segmentos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(narr, open(f'{a.pasta}/narr.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'narracao.wav: {t:.1f} s, {len(segs)} falas, {len(narr)} palavras ({interp} com tempo interpolado)')
