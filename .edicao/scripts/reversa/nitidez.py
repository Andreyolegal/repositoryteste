# Nitidez de cada quadro, faixa de detalhe e barras de cada trecho do vídeo de exemplo.
# Base: limpeza/nitido.py (faixa por trecho) e limpeza/bordas.py (bordas retas e nitidez quadro a quadro), agora
# para qualquer vídeo, com os trechos lidos do cortes.json.
#
# uso: python3 -I nitidez.py <video.mp4 ou pasta de quadros> <cortes.json> <saida.json> [--fps 30] [--frac 0.5]
#
# Mede, para cada trecho:
# - nitidez: mediana da variância do Laplaciano (numa cópia com 684 px de largura). Quadros abaixo de
#   --frac × a mediana ficam como "borrados" (transição com zoom ou desfoque do criador: não usar). Quadros
#   escuros (brilho médio < 35) ficam marcados à parte, porque enganam a medida;
# - faixa (y e x): onde está o detalhe, pelo mesmo método do nitido.py (Laplaciano médio por linha em 6 quadros
#   do trecho, limiar de 0,35 × p90, maior bloco, buracos de até 25 linhas emendados, margem de 6 px).
#   É a dica de enquadramento que as /cenas usaram no vídeo da corrida;
# - barras: só quando a faixa termina numa borda reta que atravessa a imagem inteira, em todos os quadros do
#   trecho (como no bordas.py: mediana de |dy| > 4,5). É aí que começa uma barra borrada ou preta de verdade.
#   "area_util" é o que fica entre as barras (sem barra, é o quadro inteiro).
# A saída vem em pixels do vídeo original, mais as frações da altura e da largura.
#
# Armadilhas:
# - O enquadramento muda entre trechos: por isso tudo é medido trecho a trecho.
# - Quadros escuros enganam a medida.
# - A faixa segue o detalhe, não a nitidez: céu, estrada lisa ou fundo chapado de desenho animado ficam de fora
#   mesmo estando nítidos. Para saber o que é barra de verdade, use "barras" / "area_util" e confira na folha.
# - Confere com o nitido.py: no vídeo da corrida (17 trechos), a faixa saiu igual, com no máximo 1 px de diferença.
import cv2, numpy as np, json, argparse, os, glob

ap = argparse.ArgumentParser()
ap.add_argument('entrada'); ap.add_argument('cortes'); ap.add_argument('saida')
ap.add_argument('--fps', type=float, default=None)
ap.add_argument('--frac', type=float, default=0.5)
a = ap.parse_args()
LARG = 684

def quadros(ent):
    if os.path.isdir(ent):
        for f in sorted(glob.glob(os.path.join(ent, '*.jpg'))):
            yield cv2.imread(f, cv2.IMREAD_COLOR)
    else:
        cap = cv2.VideoCapture(ent)
        while True:
            ok, f = cap.read()
            if not ok: break
            yield f

dados = json.load(open(a.cortes))
fps = a.fps or dados.get('fps') or 30.0

lapvar, luma, linhas, colunas, deg_y, deg_x = [], [], [], [], [], []
H0 = W0 = None
for f in quadros(a.entrada):
    if H0 is None: H0, W0 = f.shape[:2]
    alt = round(LARG * H0 / W0)
    g = cv2.cvtColor(cv2.resize(f, (LARG, alt), interpolation=cv2.INTER_AREA if W0 > LARG else cv2.INTER_LINEAR),
                     cv2.COLOR_BGR2GRAY).astype(np.float32)
    lap = cv2.Laplacian(g, cv2.CV_32F)
    lapvar.append(float(lap.var())); luma.append(float(g.mean()))
    la = np.abs(lap); linhas.append(la.mean(axis=1)); colunas.append(la.mean(axis=0))
    # bordas retas: degrau que atravessa a imagem inteira (mediana entre colunas / entre linhas)
    deg_y.append(np.median(np.abs(np.diff(cv2.GaussianBlur(g, (1, 5), 0), axis=0)), axis=1).astype(np.float16))
    deg_x.append(np.median(np.abs(np.diff(cv2.GaussianBlur(g, (5, 1), 0), axis=1)), axis=0).astype(np.float16))
N = len(lapvar); lapvar = np.array(lapvar); luma = np.array(luma)
ALT = round(LARG * H0 / W0)

def faixa(perfis, tam):
    acc = np.sum(perfis, axis=0)
    acc = np.convolve(acc, np.ones(15) / 15, 'same'); thr = 0.35 * np.percentile(acc, 90)
    ys = np.where(acc > thr)[0]
    if len(ys) == 0: return 0, tam
    bl = np.split(ys, np.where(np.diff(ys) > 25)[0] + 1); b0 = max(bl, key=len)
    y0, y1 = int(b0.min()), int(b0.max())
    return max(0, y0 + 6), min(tam, y1 - 6)

def borda(degraus, perto, tam):
    # a borda tem de aparecer em todos os quadros da amostra (o mínimo entre eles)
    if perto <= 12 or perto >= tam - 12: return None
    mn = np.min(np.array(degraus, dtype=np.float32), axis=0)
    i0, i1 = max(3, perto - 15), min(len(mn) - 3, perto + 16)
    if i1 <= i0: return None
    i = i0 + int(np.argmax(mn[i0:i1]))
    return i if mn[i] > 4.5 else None

def intervalos(qs):
    res = []
    for q in qs:
        if res and q == res[-1][1] + 1: res[-1][1] = q
        else: res.append([q, q])
    return res

nao_usar = set()
for a0, a1 in dados.get('nao_usar', []):
    nao_usar.update(range(a0, a1 + 1))

k, kx = H0 / ALT, W0 / LARG
trechos = []
for t in dados['trechos']:
    q0, q1 = t['q0'], min(t['q1'], N - 1)
    qs = [q for q in range(q0, q1 + 1) if q not in nao_usar]
    if not qs: continue
    med = float(np.median(lapvar[qs]))
    borr = [q for q in qs if lapvar[q] < a.frac * med and luma[q] >= 35]
    esc = [q for q in qs if luma[q] < 35]
    # 6 quadros espalhados no trecho, como no nitido.py (tempos de ini+0,1 a fim-0,1)
    ini, fim = q0 / fps, (q1 + 1) / fps
    ts = np.linspace(ini + 0.1, fim - 0.1, 6) if fim - ini > 0.25 else [(ini + fim) / 2]
    amostra = sorted(set(min(q1, max(q0, int(round(tt * fps)))) for tt in ts))
    y0, y1 = faixa([linhas[q] for q in amostra], ALT)
    x0, x1 = faixa([colunas[q] for q in amostra], LARG)
    b = {'cima': borda([deg_y[q] for q in amostra], y0 - 6, ALT),
         'baixo': borda([deg_y[q] for q in amostra], y1 + 6, ALT),
         'esq': borda([deg_x[q] for q in amostra], x0 - 6, LARG),
         'dir': borda([deg_x[q] for q in amostra], x1 + 6, LARG)}
    util = [b['esq'] + 1 if b['esq'] is not None else 0, b['cima'] + 1 if b['cima'] is not None else 0,
            b['dir'] if b['dir'] is not None else LARG, b['baixo'] if b['baixo'] is not None else ALT]
    trechos.append({
        'id': t['id'], 'q0': q0, 'q1': q1, 'ini': t['ini'], 'fim': t['fim'],
        'nitidez': round(med, 1),
        'borrados': intervalos(borr), 'escuros': intervalos(esc),
        'quadros_usaveis': len(qs) - len(borr),
        'faixa_y': [round(y0 * k), round(y1 * k)], 'faixa_x': [round(x0 * kx), round(x1 * kx)],
        'faixa_y_frac': [round(y0 / ALT, 3), round(y1 / ALT, 3)],
        'faixa_x_frac': [round(x0 / LARG, 3), round(x1 / LARG, 3)],
        'faixa_y_684': [y0, y1],
        'barras': {lado: (None if v is None else round(v * (k if lado in ('cima', 'baixo') else kx)))
                   for lado, v in b.items()},
        'area_util': [round(util[0] * kx), round(util[1] * k), round(util[2] * kx), round(util[3] * k)],
    })

saida = {'entrada': os.path.abspath(a.entrada), 'largura': W0, 'altura': H0, 'fps': fps, 'quadros': N,
         'frac': a.frac, 'trechos': trechos,
         'nitidez_quadro': [round(float(x), 1) for x in lapvar], 'brilho_quadro': [round(float(x), 1) for x in luma]}
json.dump(saida, open(a.saida, 'w'), ensure_ascii=False)
print(f'{N} quadros {W0}x{H0} · {len(trechos)} trechos · nitidez mediana {np.median(lapvar):.0f}')
for t in trechos:
    nb = sum(b_ - a_ + 1 for a_, b_ in t['borrados'])
    bar = ','.join(f'{l}={v}' for l, v in t['barras'].items() if v is not None) or 'sem barras'
    print(f"  {t['id']} {t['ini']:7.2f}–{t['fim']:7.2f}  nitidez {t['nitidez']:7.1f}  borrados {nb:3d}  "
          f"faixa y {t['faixa_y'][0]:4d}–{t['faixa_y'][1]:4d}  {bar}  útil {t['area_util']}")
