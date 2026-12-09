# Textos e marcas queimados no vídeo de exemplo.
#
# uso:
#   python3 -I textos.py marcas <pasta_quadros> <cortes.json> <saida.json>
#       Marca fixa (logo do canal, @, marca d'água parada): pixels que ficam iguais em cenas diferentes (o quadro
#       do meio de cada trecho) e que têm desenho. Sai a caixa de cada marca e em quais trechos ela aparece.
#   python3 -I textos.py legendas <pasta_quadros> <saida.json> --faixa y0:y1[:x0:x1] [--cor amarelo|branco] [--fps 30]
#       Legenda queimada numa faixa (o Claude acha a faixa olhando a folha de trechos): letras da cor dada, com
#       contorno escuro, do tamanho de letra e alinhadas (3 ou mais). Sai cada legenda (início, fim, caixa) e a
#       folha <saida sem .json>_folha_NN.jpg, com um recorte por legenda, para o Claude ler.
#   Faixa em pixels do vídeo original (ou em frações, se todos os números forem <= 1).
#
# Armadilhas:
# - Desenho com contorno preto (cabelo ou roupa amarela) parece letra: por isso só contam componentes do tamanho
#   de letra, alinhados numa linha. Se a folha mostrar recorte sem texto, aperte a faixa.
# - Marca que pula de lugar (marca d'água do TikTok) não sai como "fixa": procure na folha de trechos.
# - Texto desenhado na cena (placa, quadro-negro) não é legenda: é parte da imagem.
# - Legenda que aparece palavra por palavra vira várias legendas seguidas (uma por estado do texto).
import cv2, numpy as np, json, argparse, os, glob
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument('modo', choices=['marcas', 'legendas'])
ap.add_argument('quadros'); ap.add_argument('arq1'); ap.add_argument('arq2', nargs='?')
ap.add_argument('--faixa', default=None)
ap.add_argument('--cor', default='amarelo', choices=['amarelo', 'branco'])
ap.add_argument('--fps', type=float, default=30.0)
a = ap.parse_args()

def fonte(t):
    for f in ['/usr/share/fonts/opentype/inter/Inter-Bold.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
        if os.path.exists(f): return ImageFont.truetype(f, t)
    return ImageFont.load_default()

def seg(t): return f'{t:.2f}'.replace('.', ',')

arqs = sorted(glob.glob(os.path.join(a.quadros, '*.jpg')))
amostra = cv2.imread(arqs[0]); H0, W0 = amostra.shape[:2]

if a.modo == 'marcas':
    dados = json.load(open(a.arq1))
    tr = [t for t in dados['trechos'] if not t.get('curto')]
    meios = [(t['q0'] + t['q1']) // 2 for t in tr]
    ims = [cv2.imread(arqs[q], cv2.IMREAD_REDUCED_COLOR_2) for q in meios]
    st = np.stack(ims).astype(np.int16)
    med = np.median(st, axis=0)
    igual = np.abs(st - med).max(axis=3) < 14
    fixo = (igual.mean(axis=0) >= 0.6).astype(np.uint8)
    g = cv2.cvtColor(med.astype(np.uint8), cv2.COLOR_BGR2GRAY)
    borda = cv2.dilate(cv2.Canny(g, 50, 150), np.ones((5, 5), np.uint8))
    fixo = cv2.morphologyEx(fixo, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    fixo = cv2.morphologyEx(fixo, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(fixo, 8)
    h, w = fixo.shape; esc = W0 / w
    marcas = []
    for i in range(1, n):
        x, y, ww, hh, area = stats[i]
        if area < 0.0008 * h * w: continue
        comp = lab == i
        if (borda[comp] > 0).mean() < 0.15: continue  # região lisa igual em várias cenas: não é marca
        pres = []
        for t, im in zip(tr, ims):
            d = np.abs(im[comp].astype(np.int16) - med[comp]).max(axis=1)
            pres.append(bool((d < 14).mean() >= 0.6))
        marcas.append({'id': f'm{len(marcas) + 1}', 'caixa': [round(x * esc), round(y * esc), round((x + ww) * esc), round((y + hh) * esc)],
                       'presente_em': [t['id'] for t, p in zip(tr, pres) if p],
                       'ausente_em': [t['id'] for t, p in zip(tr, pres) if not p]})
    json.dump({'marcas': marcas, 'trechos_olhados': len(tr)}, open(a.arq2, 'w'), ensure_ascii=False, indent=1)
    # recorte de cada marca, para conferir
    if marcas:
        tiles = []
        for m in marcas:
            x0, y0, x1, y1 = m['caixa']; pad = 12
            q = meios[[t['id'] for t in tr].index(m['presente_em'][0])] if m['presente_em'] else meios[0]
            im = Image.open(arqs[q]).convert('RGB').crop((max(0, x0 - pad), max(0, y0 - pad), min(W0, x1 + pad), min(H0, y1 + pad)))
            tiles.append(im)
        W = sum(t.width for t in tiles) + 10 * (len(tiles) + 1); Hh = max(t.height for t in tiles) + 40
        out = Image.new('RGB', (W, Hh), (25, 25, 25)); x = 10; dr = ImageDraw.Draw(out)
        for m, t in zip(marcas, tiles):
            out.paste(t, (x, 34)); dr.text((x, 6), f"{m['id']} {m['caixa']}", font=fonte(16), fill=(255, 230, 0)); x += t.width + 10
        out.save(a.arq2.replace('.json', '_recortes.jpg'), quality=90)
    print(f'{len(marcas)} marca(s) fixa(s) em {len(tr)} trechos olhados')
    for m in marcas:
        print(f"  {m['id']} caixa {m['caixa']} · presente em {len(m['presente_em'])} · ausente em {m['ausente_em']}")
    raise SystemExit

# ---------- legendas ----------
fx = [float(v) for v in a.faixa.split(':')]
if all(v <= 1 for v in fx): fx = [fx[0] * H0, fx[1] * H0] + ([fx[2] * W0, fx[3] * W0] if len(fx) == 4 else [])
y0, y1 = int(fx[0]), int(fx[1]); x0, x1 = (int(fx[2]), int(fx[3])) if len(fx) == 4 else (0, W0)
red = 2 if W0 >= 1000 else 1
flag = cv2.IMREAD_REDUCED_COLOR_2 if red == 2 else cv2.IMREAD_COLOR
by0, by1, bx0, bx1 = y0 // red, y1 // red, x0 // red, x1 // red
BH = by1 - by0
kern = np.ones((3, 3), np.uint8)

def letras(band):
    hsv = cv2.cvtColor(band, cv2.COLOR_BGR2HSV)
    Hh, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    if a.cor == 'amarelo': m = (Hh >= 18) & (Hh <= 40) & (S >= 110) & (V >= 170)
    else: m = (S <= 50) & (V >= 205)
    escuro = V <= 80
    n, lab, stats, cent = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    cs = []
    for i in range(1, n):
        x, y, w, h, area = stats[i]
        if area < 4 or h > 0.9 * BH or w > 1.3 * BH or h < 0.12 * BH: continue
        ya, yb, xa, xb = max(0, y - 3), min(band.shape[0], y + h + 3), max(0, x - 3), min(band.shape[1], x + w + 3)
        comp = (lab[ya:yb, xa:xb] == i).astype(np.uint8)
        anel = (cv2.dilate(comp, kern, iterations=2) > 0) & (comp == 0)
        if anel.sum() == 0 or escuro[ya:yb, xa:xb][anel].mean() < 0.45: continue
        cs.append((x, y, w, h, cent[i][1]))
    if len(cs) < 3: return None
    cy = np.median([c[4] for c in cs])
    cs = [c for c in cs if abs(c[4] - cy) <= 0.25 * BH]
    if len(cs) < 3: return None
    return (min(c[0] for c in cs), min(c[1] for c in cs), max(c[0] + c[2] for c in cs), max(c[1] + c[3] for c in cs), len(cs))

res = []
for q, f in enumerate(arqs):
    im = cv2.imread(f, flag)
    res.append(letras(im[by0:by1, bx0:bx1]))
N = len(res)
tem = np.array([r is not None for r in res])
xa = np.array([r[0] if r else np.nan for r in res], dtype=float); xb = np.array([r[2] if r else np.nan for r in res], dtype=float)

def mediana_mov(v, k=5):
    out = v.copy()
    for i in range(len(v)):
        j = v[max(0, i - k // 2):i + k // 2 + 1]; j = j[~np.isnan(j)]
        if len(j): out[i] = np.median(j)
    return out
xa_s, xb_s = mediana_mov(xa), mediana_mov(xb)
tol = max(3, 0.02 * (bx1 - bx0))

# preenche buracos de até 2 quadros sem letra no meio de uma legenda
for i in range(1, N - 2):
    if not tem[i] and tem[i - 1]:
        for j in (1, 2):
            if i + j < N and tem[i + j]: tem[i:i + j] = True; break

legs = []; atual = None
for q in range(N):
    if not tem[q]:
        if atual: legs.append(atual); atual = None
        continue
    if atual and not np.isnan(xa_s[q]) and (abs(xa_s[q] - atual['xa']) > tol or abs(xb_s[q] - atual['xb']) > tol):
        legs.append(atual); atual = None
    if atual is None:
        atual = {'q0': q, 'q1': q, 'xa': xa_s[q], 'xb': xb_s[q], 'caixas': []}
    atual['q1'] = q
    if res[q]: atual['caixas'].append(res[q])
if atual: legs.append(atual)
legs = [l for l in legs if l['q1'] - l['q0'] + 1 >= 4 and l['caixas']]

saida = []
for n, l in enumerate(legs):
    c = np.array([cx[:4] for cx in l['caixas']])
    cx0, cy0, cx1, cy1 = np.median(c[:, 0]), np.median(c[:, 1]), np.median(c[:, 2]), np.median(c[:, 3])
    saida.append({'id': f'L{n + 1:02d}', 'q0': l['q0'], 'q1': l['q1'], 'ini': round(l['q0'] / a.fps, 3),
                  'fim': round((l['q1'] + 1) / a.fps, 3),
                  'caixa': [round((bx0 + cx0) * red), round((by0 + cy0) * red), round((bx0 + cx1) * red), round((by0 + cy1) * red)]})
json.dump({'faixa': [x0, y0, x1, y1], 'cor': a.cor, 'fps': a.fps, 'quadros_com_legenda': int(tem.sum()),
           'legendas': saida}, open(a.arq1, 'w'), ensure_ascii=False, indent=1)
print(f'{len(saida)} legendas · {int(tem.sum())} de {N} quadros com legenda na faixa y {y0}–{y1}')

# folha: um recorte por legenda, para ler
base = a.arq1[:-5] if a.arq1.endswith('.json') else a.arq1
porpag, rot = 26, 190
for p in range(0, len(saida), porpag):
    linhas = []
    for L in saida[p:p + porpag]:
        x_0, y_0, x_1, y_1 = L['caixa']; mh = int(0.5 * (y_1 - y_0)) + 4
        q = (L['q0'] + L['q1']) // 2
        im = Image.open(arqs[q]).convert('RGB').crop((max(0, x_0 - 16), max(0, y_0 - mh), min(W0, x_1 + 16), min(H0, y_1 + mh)))
        alt = 46; im = im.resize((max(1, round(im.width * alt / im.height)), alt))
        if im.width > 900: im = im.resize((900, alt))
        lin = Image.new('RGB', (rot + 900, alt + 6), (20, 20, 20)); lin.paste(im, (rot, 3))
        ImageDraw.Draw(lin).text((6, 14), f"{L['id']} {seg(L['ini'])}–{seg(L['fim'])}", font=fonte(17), fill=(255, 230, 0))
        linhas.append(lin)
    out = Image.new('RGB', (rot + 900, sum(l.height for l in linhas)), (20, 20, 20)); y = 0
    for l in linhas: out.paste(l, (0, y)); y += l.height
    out.save(f'{base}_folha_{p // porpag + 1:02d}.jpg', quality=90)
    print(f'{base}_folha_{p // porpag + 1:02d}.jpg')
