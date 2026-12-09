# Folhas de contato: é isto que o Claude olha, em vez de abrir quadros soltos.
#
# uso:
#   python3 -I folha.py trechos <pasta_quadros> <cortes.json> <saida_prefixo> [--por-pagina 24] [--colunas 6] [--largura 300]
#       um quadro do MEIO de cada trecho (nunca o da borda), numerado (t01…) e com o tempo -> <prefixo>_01.jpg, _02.jpg…
#   python3 -I folha.py cortes <pasta_quadros> <cortes.json> <saida_prefixo> [--largura 220]
#       para conferir o limiar: cada corte (antes | depois), cada flash e transição gradual (antes | meio | depois)
#       e os "quase" (candidatos que ficaram abaixo do limiar). Um corte de verdade tem duas cenas diferentes;
#       um "quase" que é corte de verdade pede --k ou --min menor no cortes.py.
#   python3 -I folha.py tempos <pasta_quadros> <saida.jpg> --tempos 1.0,2.5,… [--fps 30] [--colunas 4] [--largura 320]
#       quadros soltos em tempos escolhidos
#
# A pasta de quadros tem 00000.jpg, 00001.jpg… (o número do arquivo é o número do quadro, começando em 0).
import json, argparse, os, math
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument('modo', choices=['trechos', 'cortes', 'tempos'])
ap.add_argument('quadros')
ap.add_argument('arq1', help='cortes.json (trechos/cortes) ou a saída .jpg (tempos)')
ap.add_argument('arq2', nargs='?', help='prefixo da saída (trechos/cortes)')
ap.add_argument('--por-pagina', type=int, default=24)
ap.add_argument('--colunas', type=int, default=None)
ap.add_argument('--largura', type=int, default=None)
ap.add_argument('--tempos', default='')
ap.add_argument('--fps', type=float, default=30.0)
a = ap.parse_args()

def fonte(t):
    for f in ['/usr/share/fonts/opentype/inter/Inter-Bold.otf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
        if os.path.exists(f): return ImageFont.truetype(f, t)
    return ImageFont.load_default()

def quadro(q, larg):
    q = max(0, q)
    caminho = os.path.join(a.quadros, f'{q:05d}.jpg')
    if not os.path.exists(caminho):
        im = Image.new('RGB', (larg, larg * 9 // 16), (60, 0, 0)); return im
    im = Image.open(caminho).convert('RGB')
    return im.resize((larg, round(larg * im.height / im.width)), Image.LANCZOS)

def rotulo(im, txt, cor=(255, 230, 0), pos='topo'):
    d = ImageDraw.Draw(im); f = fonte(max(12, im.width // 16))
    x0, y0, x1, y1 = d.textbbox((0, 0), txt, font=f)
    y = 4 if pos == 'topo' else im.height - (y1 - y0) - 12
    d.rectangle([2, y - 2, 2 + (x1 - x0) + 10, y + (y1 - y0) + 8], fill=(0, 0, 0))
    d.text((7, y - y0 + 2), txt, font=f, fill=cor)
    return im

def grade(tiles, colunas, saida, margem=4, fundo=(20, 20, 20)):
    if not tiles: return
    tw = max(t.width for t in tiles); th = max(t.height for t in tiles)
    lin = math.ceil(len(tiles) / colunas)
    W = colunas * tw + (colunas + 1) * margem; H = lin * th + (lin + 1) * margem
    out = Image.new('RGB', (W, H), fundo)
    for n, t in enumerate(tiles):
        c, l = n % colunas, n // colunas
        out.paste(t, (margem + c * (tw + margem), margem + l * (th + margem)))
    out.save(saida, quality=88)
    print(saida, f'{W}x{H}', len(tiles), 'quadros')

def seg(t): return f'{t:.2f}'.replace('.', ',')

if a.modo == 'tempos':
    larg = a.largura or 320
    ts = [float(x) for x in a.tempos.split(',') if x.strip()]
    tiles = [rotulo(quadro(round(t * a.fps), larg), f'{seg(t)}s') for t in ts]
    grade(tiles, a.colunas or 4, a.arq1)
    raise SystemExit

dados = json.load(open(a.arq1)); fps = dados['fps']
amostra = Image.open(os.path.join(a.quadros, '00000.jpg'))
vertical = amostra.height > amostra.width

if a.modo == 'trechos':
    larg = a.largura or (200 if vertical else 300)
    col = a.colunas or (8 if vertical else 6)
    tr = dados['trechos']
    for p in range(0, len(tr), a.por_pagina):
        tiles = []
        for t in tr[p:p + a.por_pagina]:
            meio = (t['q0'] + t['q1']) // 2
            im = quadro(meio, larg)
            rotulo(im, f"{t['id']} {seg(t['ini'])}–{seg(t['fim'])}")
            if t.get('curto'): rotulo(im, 'CURTO', cor=(255, 80, 80), pos='base')
            tiles.append(im)
        grade(tiles, col, f'{a.arq2}_{p // a.por_pagina + 1:02d}.jpg')

if a.modo == 'cortes':
    larg = a.largura or (150 if vertical else 220)
    pares = []
    for n, c in enumerate(dados['cortes']):
        antes = c['transicao'][0] - 1 if 'transicao' in c else c['q'] - 1
        pares.append(([antes, c['q']], f"c{n + 1:02d} q{c['q']} {seg(c['t'])}s r{c['razao']:g}", (255, 230, 0)))
    for f in dados['flashes']:
        pares.append(([f['q0'] - 1, f['q0'], f['q1'] + 1], f"flash q{f['q0']} {seg(f['t'])}s", (255, 140, 0)))
    for g in dados['graduais']:
        pares.append(([g['q0'], (g['q0'] + g['q1']) // 2, g['q1']], f"gradual {seg(g['t0'])}–{seg(g['t1'])}s", (120, 200, 255)))
    for qz in dados['quase']:
        pares.append(([qz['q'] - 1, qz['q']], f"quase q{qz['q']} {seg(qz['t'])}s r{qz['razao']:g}", (255, 90, 170)))
    # cada caso vira uma tira (2 ou 3 quadros lado a lado); 3 tiras por linha
    tiras = []
    for qs, txt, cor in pares:
        ims = [quadro(q, larg) for q in qs]
        w = sum(i.width for i in ims) + 2 * (len(ims) - 1); h = ims[0].height
        t = Image.new('RGB', (w, h), (0, 0, 0)); x = 0
        for i in ims: t.paste(i, (x, 0)); x += i.width + 2
        tiras.append(rotulo(t, txt, cor=cor))
    porpag = 30
    for p in range(0, len(tiras), porpag):
        grade(tiras[p:p + porpag], 3, f'{a.arq2}_{p // porpag + 1:02d}.jpg', margem=6)
