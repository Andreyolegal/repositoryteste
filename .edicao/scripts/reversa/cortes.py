# Acha os cortes do vídeo de exemplo pela diferença entre quadros vizinhos (todos os quadros).
#
# uso: python3 -I cortes.py <video.mp4 ou pasta de quadros> <saida.json> [--fps 30] [--k 3.0] [--min 12]
#      (pasta de quadros: arquivos 00000.jpg, 00001.jpg… — o número do arquivo é o número do quadro)
#
# Como decide (parecido com o AdaptiveDetector do PySceneDetect):
# - score[i] = diferença média entre o quadro i-1 e o i, em HSV (0–255), numa cópia pequena e levemente borrada;
# - candidato a corte: score[i] >= --min E score[i] >= --k × a mediana dos vizinhos (±--janela quadros, sem o próprio);
# - candidatos colados (menos de --min-trecho quadros entre eles) formam um grupo:
#     · se a imagem volta ao que era depois do grupo, é um FLASH (não é corte; os quadros do meio são "não usar");
#     · se não volta, é um corte COM TRANSIÇÃO (flash branco, quadro de efeito): o corte entra no último candidato
#       e os quadros do meio vão para "nao_usar";
# - transição gradual (fusão, cortina, zoom de transição): o quadro de 8 antes é muito diferente sem nenhum corte
#   no meio. Vai para "graduais", para conferir na folha (não vira corte sozinha).
# Sai: cortes, flashes, graduais, quase (candidatos logo abaixo do limiar, para conferir), nao_usar, trechos
#      e o score de cada quadro.
#
# Armadilhas:
# - Limiar fixo erra em cena escura e em flash: por isso o limiar é relativo aos vizinhos, e os "quase" vão para a folha.
# - Movimento rápido (dança, carro em alta) sobe o score sem ser corte: o histograma (hist) ajuda a separar.
# - Sempre conferir na folha (folha.py cortes) antes de usar os trechos. Ajuste --k / --min e rode de novo se precisar.
import cv2, numpy as np, json, argparse, os, glob

ap = argparse.ArgumentParser()
ap.add_argument('entrada'); ap.add_argument('saida')
ap.add_argument('--fps', type=float, default=None, help='obrigatório para pasta de quadros (padrão 30)')
ap.add_argument('--k', type=float, default=3.0)
ap.add_argument('--min', type=float, default=12.0)
ap.add_argument('--janela', type=int, default=15)
ap.add_argument('--min-trecho', type=int, default=6)
a = ap.parse_args()

LARG = 128

def quadros(ent):
    if os.path.isdir(ent):
        for f in sorted(glob.glob(os.path.join(ent, '*.jpg'))):
            yield cv2.imread(f, cv2.IMREAD_REDUCED_COLOR_4)
    else:
        cap = cv2.VideoCapture(ent)
        while True:
            ok, f = cap.read()
            if not ok: break
            yield f

if os.path.isdir(a.entrada):
    fps = a.fps or 30.0
else:
    fps = a.fps or cv2.VideoCapture(a.entrada).get(cv2.CAP_PROP_FPS)

peq, hists = [], []
for f in quadros(a.entrada):
    h, w = f.shape[:2]
    p = cv2.resize(f, (LARG, max(1, round(LARG * h / w))), interpolation=cv2.INTER_AREA)
    p = cv2.GaussianBlur(p, (3, 3), 0)
    hsv = cv2.cvtColor(p, cv2.COLOR_BGR2HSV)
    peq.append(hsv)
    hi = cv2.calcHist([hsv], [0, 1, 2], None, [12, 4, 4], [0, 180, 0, 256, 0, 256])
    hists.append(cv2.normalize(hi, hi).flatten())
N = len(peq)

def dist(i, j):
    A = peq[i].astype(np.int16); B = peq[j].astype(np.int16)
    dh = np.abs(A[..., 0] - B[..., 0]); dh = np.minimum(dh, 180 - dh) * 2.0
    sat = np.minimum(A[..., 1], B[..., 1]) / 255.0          # matiz só conta onde há cor
    ds = np.abs(A[..., 1] - B[..., 1]); dv = np.abs(A[..., 2] - B[..., 2])
    return float((np.mean(dh * sat) + np.mean(ds) + np.mean(dv)) / 3.0)

def hdist(i, j):
    return float(cv2.compareHist(hists[i], hists[j], cv2.HISTCMP_BHATTACHARYYA))

score = np.zeros(N); hist = np.zeros(N)
for i in range(1, N):
    score[i] = dist(i - 1, i); hist[i] = hdist(i - 1, i)

W = a.janela
med = np.zeros(N); razao = np.zeros(N)
for i in range(1, N):
    viz = np.concatenate([score[max(1, i - W):i], score[i + 1:min(N, i + W + 1)]])
    med[i] = max(float(np.median(viz)) if len(viz) else 0.0, 1.0)
    razao[i] = score[i] / med[i]

cand = [i for i in range(1, N) if score[i] >= a.min and razao[i] >= a.k]

# agrupa candidatos colados
grupos = []
for i in cand:
    if grupos and i - grupos[-1][-1] < a.min_trecho:
        grupos[-1].append(i)
    else:
        grupos.append([i])

cortes, flashes, nao_usar = [], [], []
for g in grupos:
    i0, i1 = g[0], g[-1]
    # a imagem volta ao que era? compara o quadro antes do grupo com os quadros logo depois
    depois = [i1 + j for j in range(0, 3) if i1 + j < N]
    volta = min((dist(i0 - 1, j) for j in depois), default=999)
    pico = max(score[i] for i in g)
    if volta < 0.35 * pico:
        fim = next((j for j in depois if dist(i0 - 1, j) < 0.35 * pico), i1)
        flashes.append({'q0': i0, 'q1': fim - 1, 't': round(i0 / fps, 3), 'pico': round(pico, 1)})
        nao_usar.append([i0, fim - 1])
        continue
    q = i1  # o trecho novo começa no último candidato do grupo
    c = {'q': q, 't': round(q / fps, 3), 'score': round(float(score[q]), 1),
         'razao': round(float(razao[q]), 1), 'hist': round(float(hist[q]), 2)}
    if len(g) > 1:
        c['transicao'] = [i0, i1 - 1]
        nao_usar.append([i0, i1 - 1])
    cortes.append(c)

# transições graduais: muda muito em 8 quadros sem nenhum corte no meio
pos_corte = set()
for c in cortes:
    for j in range(c['q'] - 8, c['q'] + 9): pos_corte.add(j)
for f in flashes:
    for j in range(f['q0'] - 8, f['q1'] + 9): pos_corte.add(j)
grad = []
for i in range(8, N):
    if i in pos_corte: continue
    if max(score[i - 7:i + 1]) >= a.min: continue
    if dist(i - 8, i) >= 2 * a.min and hdist(i - 8, i) >= 0.35:
        if grad and i - grad[-1][1] <= 2: grad[-1][1] = i
        else: grad.append([i - 8, i])
graduais = [{'q0': g0, 'q1': g1, 't0': round(g0 / fps, 3), 't1': round(g1 / fps, 3)} for g0, g1 in grad]

# quase: candidatos logo abaixo do limiar (para conferir na folha)
ja = set(cand)
quase = sorted([i for i in range(1, N) if i not in ja and score[i] >= a.min / 2 and razao[i] >= a.k / 2],
               key=lambda i: -razao[i])[:24]
quase = [{'q': i, 't': round(i / fps, 3), 'score': round(float(score[i]), 1), 'razao': round(float(razao[i]), 1),
          'hist': round(float(hist[i]), 2)} for i in sorted(quase)]

# trechos: entre um corte e o próximo, sem os quadros de transição
inicios = [0] + [c['q'] for c in cortes]
trechos = []
for n, q0 in enumerate(inicios):
    q1 = (inicios[n + 1] - 1) if n + 1 < len(inicios) else N - 1
    c = cortes[n] if n < len(cortes) else None  # o corte que fecha este trecho
    if c and 'transicao' in c: q1 = c['transicao'][0] - 1
    t = {'id': f't{n + 1:02d}', 'q0': q0, 'q1': q1, 'ini': round(q0 / fps, 3), 'fim': round((q1 + 1) / fps, 3),
         'dur': round((q1 - q0 + 1) / fps, 3)}
    if q1 - q0 + 1 < a.min_trecho: t['curto'] = True
    trechos.append(t)

saida = {'entrada': os.path.abspath(a.entrada), 'quadros': N, 'fps': fps,
         'parametros': {'k': a.k, 'min': a.min, 'janela': a.janela, 'min_trecho': a.min_trecho},
         'cortes': cortes, 'flashes': flashes, 'graduais': graduais, 'quase': quase,
         'nao_usar': nao_usar, 'trechos': trechos,
         'score': [round(float(x), 2) for x in score], 'hist': [round(float(x), 3) for x in hist]}
json.dump(saida, open(a.saida, 'w'), ensure_ascii=False)
print(f'{N} quadros a {fps:g} fps · {len(cortes)} cortes · {len(flashes)} flashes · '
      f'{len(graduais)} transições graduais · {len(quase)} "quase" · {len(trechos)} trechos')
for c in cortes:
    print(f"  corte q{c['q']:5d}  {c['t']:7.2f}s  score {c['score']:5.1f}  razão {c['razao']:5.1f}  hist {c['hist']:.2f}"
          + (f"  transição {c['transicao']}" if 'transicao' in c else ''))
for f in flashes: print(f"  flash q{f['q0']}–{f['q1']}  {f['t']:.2f}s")
for g in graduais: print(f"  gradual q{g['q0']}–{g['q1']}  {g['t0']:.2f}–{g['t1']:.2f}s")
