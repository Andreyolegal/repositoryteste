# Anima uma imagem parada em 2.5D, sem IA de vídeo (roda na CPU):
# câmera por tomada (cortes secos), paralaxe pela profundidade, deformações locais
# (soluço, respiração, braço, flores, queixo falando), lágrimas, moeda, poeira no ar,
# balões no estilo da imagem e cartão final. Saída: 1080x1920 (prévia) ou 2160x3840.
# Opcionais no JSON (o padrão mantém o comportamento antigo): "baloes": false (sem balões; o queixo
# continua mexendo pelas "falas"), "poeira": false, "chuva": {"ini", "fim", "gotas", "vel", "inclina"}.
import json, math, subprocess, sys, os
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

cena = json.load(open(sys.argv[1])); saida = sys.argv[2]
OW, OH = cena.get('saida', [1080, 1920]); FPS = cena.get('fps', 30); DUR = cena['duracao']
img4 = cv2.imread(cena['imagem_x4']); K = img4.shape[1] / cena['tam_original'][0]
W0, H0 = cena['tam_original']
dep = np.load(cena['profundidade']).astype(np.float32)
dep = cv2.GaussianBlur(dep, (0, 0), 2.0)
yy, xx = np.mgrid[0:H0, 0:W0].astype(np.float32)
rng = np.random.default_rng(7)

def suave(a): return a * a * (3 - 2 * a)
def elipse(cx, cy, ax, ay, pena=0.35):
    r = np.sqrt(((xx - cx) / ax) ** 2 + ((yy - cy) / ay) ** 2)
    return np.clip((1 - r) / pena, 0, 1) ** 1.5
def capsula(p0, p1, raio, pena=10):
    p0 = np.array(p0, np.float32); p1 = np.array(p1, np.float32); d = p1 - p0; L2 = (d ** 2).sum()
    t = np.clip(((xx - p0[0]) * d[0] + (yy - p0[1]) * d[1]) / L2, 0, 1)
    dist = np.hypot(xx - (p0[0] + t * d[0]), yy - (p0[1] + t * d[1]))
    return np.clip((raio + pena - dist) / pena, 0, 1) * suave(t)

# ---------- máscaras das deformações (coordenadas da imagem original) ----------
M = {}
for nome, m in cena.get('mascaras', {}).items():
    if m['tipo'] == 'elipse': M[nome] = elipse(*m['c'], *m['eixos'], m.get('pena', 0.35))
    elif m['tipo'] == 'capsula': M[nome] = capsula(m['p0'], m['p1'], m['raio'], m.get('pena', 10))
    if 'corte_y' in m:  # some abaixo dessa altura (joelhos e chão ficam parados)
        y0, y1 = m['corte_y']; M[nome] *= np.clip((y1 - yy) / (y1 - y0), 0, 1)
    if 'prof_min' in m:  # só o que está na frente (a pessoa), não a parede atrás
        M[nome] *= np.clip((dep - m['prof_min']) / 0.04, 0, 1)

def janela(t):
    for s in cena['tomadas']:
        if s['ini'] <= t < s['fim']:
            a = suave((t - s['ini']) / (s['fim'] - s['ini']))
            c = [s['de'][i] + (s['ate'][i] - s['de'][i]) * a for i in range(3)]
            return s, c
    s = cena['tomadas'][-1]; return s, s['ate']

def falando(quem, t):
    for f in cena.get('falas', []):
        if f['quem'] == quem and f['ini'] <= t <= f['fim']: return f
    return None

def mov_queixo(t, f):  # abre e fecha em ritmo de sílaba, com envelope na fala
    e = min(1, (t - f['ini']) / 0.12, (f['fim'] - t) / 0.12)
    s = 0.5 + 0.5 * math.sin(2 * math.pi * 5.3 * t + 1.7 * math.sin(2 * math.pi * 1.9 * t))
    return max(0, e) * s

def deslocamento(t):
    dx = np.zeros((H0, W0), np.float32); dy = np.zeros((H0, W0), np.float32)
    for mv in cena.get('movimentos', []):
        a = 0.0
        tp = mv['tipo']
        if tp == 'respira': a = math.sin(2 * math.pi * t / mv['periodo'] + mv.get('fase', 0))
        elif tp == 'soluco':
            on = any(i <= t <= f for i, f in mv['quando']); fraco = mv.get('fraco_depois', 1e9)
            if on:
                ph = (t * mv['freq']) % 1.0; a = math.exp(-ph * 6) * (1 if t < fraco else 0.25)
                a *= 0.6 + 0.4 * math.sin(2 * math.pi * 0.7 * t) ** 2
        elif tp == 'balanco': a = math.sin(2 * math.pi * t / mv['periodo'] + mv.get('fase', 0))
        elif tp == 'golpe':  # sai rápido e volta devagar
            for t0 in mv['quando']:
                u = t - t0
                if 0 <= u < 0.15: a = max(a, suave(u / 0.15))
                elif 0.15 <= u < 0.9: a = max(a, 1 - suave((u - 0.15) / 0.75))
        elif tp == 'risada':
            on = any(i <= t <= f for i, f in mv['quando'])
            if on: a = abs(math.sin(2 * math.pi * mv['freq'] * t))
        elif tp == 'queixo':
            f = falando(mv['quem'], t)
            if f: a = mov_queixo(t, f)
        elif tp == 'inclina':
            for i, f in mv['quando']:
                if i <= t <= f: a = max(a, min(1, (t - i) / 0.5, (f - t) / 0.5))
        if a:
            m = M[mv['mascara']]
            dx += m * (mv['dx'] * a); dy += m * (mv['dy'] * a)
    return dx, dy

# ---------- balões no estilo da imagem (creme, contorno escuro, letra de quadrinho) ----------
BALOES = cena.get('baloes', True)
FONTE = ImageFont.truetype(cena['fonte_balao'], int(64 * OW / 1080)) if BALOES else None
def quebra(txt, n=17):
    pal, lin, cur = txt.split(), [], ''
    for p in pal:
        if len(cur) + len(p) + 1 > n and cur: lin.append(cur); cur = p
        else: cur = (cur + ' ' + p).strip()
    lin.append(cur); return lin
BAL = {}
def balao(txt):
    if txt in BAL: return BAL[txt]
    lin = quebra(txt); e = OW / 1080
    tw = max(FONTE.getbbox(l)[2] for l in lin); lh = int(78 * e)
    w, h = int(tw + 110 * e), int(lh * len(lin) + 80 * e)
    im = Image.new('RGBA', (w + 16, h + 16), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([8, 8, w + 8, h + 8], fill=(246, 240, 222, 255), outline=(30, 26, 26, 255), width=int(6 * e))
    for i, l in enumerate(lin):
        lw = FONTE.getbbox(l)[2]
        d.text(((w + 16 - lw) / 2, 8 + 40 * e + i * lh - 6 * e), l, font=FONTE, fill=(22, 20, 20, 255))
    BAL[txt] = np.array(im); return BAL[txt]

def cola(fr, rgba, x, y, alfa=1.0):
    h, w = rgba.shape[:2]; x, y = int(x), int(y)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(OW, x + w), min(OH, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = rgba[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    a = s[..., 3:4] / 255. * alfa
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - a) + s[..., 2::-1] * a).astype(np.uint8)

def desenha_balao(fr, f, t, boca):
    u = t - f['ini']; fim = f['fim'] + 0.25 - t
    if fim < 0: return
    esc = 0.5 + 0.58 * suave(min(1, u / 0.12)) - 0.08 * suave(np.clip((u - 0.12) / 0.08, 0, 1))
    alfa = min(1, fim / 0.12)
    b = balao(f['legenda']); h, w = b.shape[:2]
    bw, bh = max(2, int(w * esc)), max(2, int(h * esc)); b2 = cv2.resize(b, (bw, bh), interpolation=cv2.INTER_AREA)
    e = OW / 1080; cx, top = f.get('pos', [None, None])
    if cx is None:  # embaixo do rosto, com o rabicho subindo até a boca (não cobre os olhos)
        cx = float(np.clip(boca[0], bw / 2 + 40 * e, OW - bw / 2 - 40 * e))
        top = float(np.clip(boca[1] + 150 * e, 640 * e, 1560 * e - bh))
    x, y = cx - bw / 2, top
    bx, by = cx + (boca[0] - cx) * 0.3, y + bh * 0.12
    vx, vy = boca[0] - bx, boca[1] - by; dist = math.hypot(vx, vy)
    if vy < -40 * e and esc > 0.9:
        L = min(dist - 60 * e, 150 * e); px, py = bx + vx / dist * L, by + vy / dist * L
        pts = np.array([[bx - 32 * e, by + 6 * e], [bx + 32 * e, by + 6 * e], [px, py]], np.int32)
        ov = fr.copy(); cv2.fillPoly(ov, [pts], (222, 240, 246), cv2.LINE_AA)
        cv2.polylines(ov, [pts[[0, 2, 1]]], False, (26, 26, 30), int(6 * e), cv2.LINE_AA)
        cv2.addWeighted(ov, alfa, fr, 1 - alfa, 0, fr)
    cola(fr, b2, x, y, alfa)

# ---------- moeda (dourada, girando, quica e para) ----------
def moeda(fr, t, para_tela, esc):
    c = cena.get('moeda');
    if not c or t < c['t0']: return
    (x0, y0), (x1, y1) = c['de'], c['ate']; T = c['voo']; u = t - c['t0']
    if u < T:
        a = u / T; x = x0 + (x1 - x0) * a; y = y0 + (y1 - y0) * a - c['altura'] * 4 * a * (1 - a); gira = u * 14; vel = 1
    else:
        v = u - T; q = [(0.28, 22), (0.18, 8), (0.1, 2)]; y = y1; x = x1 + min(v, 0.6) * 18; gira = T * 14 + v * 10 * max(0, 1 - v); vel = 0
        acc = 0
        for d, hgt in q:
            if acc <= v < acc + d: y = y1 - hgt * 4 * ((v - acc) / d) * (1 - (v - acc) / d)
            acc += d
        if v >= acc: gira = None
    X, Y = para_tela(x, y); r = c['raio'] * esc
    larg = r * (abs(math.cos(gira)) * 0.85 + 0.15) if gira is not None else r
    alt = r if gira is not None else r * 0.38
    ov = fr.copy()
    cv2.ellipse(ov, (int(X + r * 0.3), int(Y + r * 0.9)), (int(r * 0.9), int(r * 0.28)), 0, 0, 360, (20, 30, 40), -1, cv2.LINE_AA)
    cv2.addWeighted(ov, 0.35, fr, 0.65, 0, fr)
    cv2.ellipse(fr, (int(X), int(Y)), (max(1, int(larg)), max(1, int(alt))), 0, 0, 360, (38, 120, 170), -1, cv2.LINE_AA)
    cv2.ellipse(fr, (int(X), int(Y)), (max(1, int(larg * 0.78)), max(1, int(alt * 0.78))), 0, 0, 360, (60, 175, 225), -1, cv2.LINE_AA)
    cv2.ellipse(fr, (int(X - larg * 0.25), int(Y - alt * 0.3)), (max(1, int(larg * 0.25)), max(1, int(alt * 0.18))), -20, 0, 360, (190, 240, 255), -1, cv2.LINE_AA)
    if u >= T and u - T < 0.35:  # brilho quando bate no chão
        g = 1 - (u - T) / 0.35; L = r * (1.2 + 1.6 * g)
        for ang in (0, math.pi / 2, math.pi / 4, 3 * math.pi / 4):
            k = 1 if ang in (0, math.pi / 2) else 0.55
            cv2.line(fr, (int(X - L * k * math.cos(ang)), int(Y - alt - L * k * math.sin(ang))), (int(X + L * k * math.cos(ang)), int(Y - alt + L * k * math.sin(ang))), (200, 245, 255), max(1, int(2 * g * OW / 1080)), cv2.LINE_AA)

# ---------- lágrimas escorrendo ----------
def lagrimas(fr, t, para_tela, esc):
    for lg in cena.get('lagrimas', []):
        if not any(i <= t <= f for i, f in lg['quando']): continue
        u = ((t + lg['fase']) % lg['periodo']) / lg['periodo']
        cam = np.array(lg['caminho'], np.float32); n = len(cam) - 1
        if u < 0.75:
            k = suave(u / 0.75) * n; i = min(int(k), n - 1); a = k - i; p = cam[i] * (1 - a) + cam[i + 1] * a
        else:  # pinga do queixo
            v = (u - 0.75) / 0.25; p = cam[-1] + np.array([0, 60 * v * v])
        X, Y = para_tela(*p); r = lg['raio'] * esc
        ov = fr.copy()
        cv2.ellipse(ov, (int(X), int(Y)), (max(1, int(r * 0.8)), max(1, int(r * 1.15))), 0, 0, 360, (235, 215, 190), -1, cv2.LINE_AA)
        cv2.addWeighted(ov, 0.55, fr, 0.45, 0, fr)
        cv2.circle(fr, (int(X - r * 0.25), int(Y - r * 0.35)), max(1, int(r * 0.32)), (255, 255, 255), -1, cv2.LINE_AA)

# ---------- poeira dourada no ar ----------
NP = 46; PO = np.column_stack([rng.uniform(0, OW, NP), rng.uniform(0, OH, NP), rng.uniform(1.5, 4.5, NP), rng.uniform(0, 6.28, NP)])
def poeira(fr, t):
    ov = np.zeros_like(fr)
    for x, y, r, f in PO:
        X = (x + 14 * t * (r / 3) + 25 * math.sin(t * 0.4 + f)) % OW; Y = (y - 9 * t * (r / 3) + 18 * math.cos(t * 0.3 + f)) % OH
        b = 0.5 + 0.5 * math.sin(t * 1.3 + f)
        cv2.circle(ov, (int(X), int(Y)), int(r * OW / 1080), (150 * b + 60, 210 * b + 40, 255 * b), -1, cv2.LINE_AA)
    ov = cv2.GaussianBlur(ov, (0, 0), 2.2 * OW / 1080)
    cv2.add(fr, (ov * 0.55).astype(np.uint8), fr)

FONTE_CARD = cena.get('fonte_cartao')

# ---------- chuva fina (riscos inclinados caindo, mais claros na frente) ----------
def chuva(fr, t):
    c = cena['chuva']
    if not (c.get('ini', 0) <= t <= c.get('fim', 1e9)): return
    a = min(1, (t - c.get('ini', 0)) / 0.6)
    n = c.get('gotas', 260); vel = c.get('vel', 2600) * OW / 1080; inc = c.get('inclina', 0.18)
    r = np.random.default_rng(11); X0 = r.uniform(-0.2 * OW, 1.2 * OW, n); Y0 = r.uniform(0, OH, n)
    L = r.uniform(26, 60, n) * OW / 1080; br = r.uniform(0.35, 1.0, n)
    ov = np.zeros_like(fr)
    for x0, y0, l, b in zip(X0, Y0, L, br):
        y = (y0 + vel * b * t) % (OH + l); x = x0 + inc * (y - y0)
        g = int(170 * b * a)
        cv2.line(ov, (int(x), int(y - l)), (int(x + inc * l), int(y)), (g, g, int(g * 0.92)), max(1, int(1.6 * OW / 1080)), cv2.LINE_AA)
    cv2.add(fr, (ov * 0.6).astype(np.uint8), fr)
    fr[:] = (fr.astype(np.float32) * (1 - 0.10 * a) + np.array([28, 18, 8], np.float32) * 0.10 * a).astype(np.uint8)
def texto_centro(fr, txt, y, tam, cor, alfa=1.0, fonte=None):
    f = ImageFont.truetype(fonte or FONTE_CARD, int(tam * OW / 1080))
    bb = f.getbbox(txt); w, h = bb[2] - bb[0], bb[3] - bb[1]
    im = Image.new('RGBA', (w + 40, h + 50), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((20 - bb[0], 20 - bb[1]), txt, font=f, fill=cor + (255,), stroke_width=int(5 * OW / 1080), stroke_fill=(10, 10, 10, 255))
    cola(fr, np.array(im), (OW - w) / 2 - 20, y * OH / 1920, alfa)

# vinheta fixa e leve calor
vy, vx = np.mgrid[0:OH, 0:OW].astype(np.float32)
VIN = (1 - 0.28 * np.clip(((vx / OW - 0.5) ** 2 + (vy / OH - 0.5) ** 2) * 2.2, 0, 1))[..., None]

gx, gy = np.meshgrid(np.arange(OW, dtype=np.float32), np.arange(OH, dtype=np.float32))
cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
       '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', saida]
so_teste = os.environ.get('SO_TESTE') == '1'
ff = None if so_teste else subprocess.Popen(cmd, stdin=subprocess.PIPE)
NF = int(round(DUR * FPS)); quadros = set(int(round(q * FPS)) for q in cena.get('quadros_teste', []))
so_teste = os.environ.get('SO_TESTE') == '1'
for n in range(NF):
    if so_teste and n not in quadros: continue
    t = n / FPS
    s, (cx, cy, h) = janela(t)
    tr = cena.get('tremor', 1.2)
    cx += tr * math.sin(t * 0.9 + 1.3) + 0.5 * tr * math.sin(t * 2.3); cy += 0.7 * tr * math.sin(t * 1.1)
    w = h * OW / OH; cx = np.clip(cx, w / 2, W0 - w / 2); cy = np.clip(cy, h / 2, H0 - h / 2)
    x0, y0 = cx - w / 2, cy - h / 2; sc = h / OH
    u = (x0 + gx * sc).astype(np.float32); v = (y0 + gy * sc).astype(np.float32)
    dx, dy = deslocamento(t)
    par = s.get('paralaxe', 0) * (t - s['ini']) / (s['fim'] - s['ini'] + 1e-6) - s.get('paralaxe', 0) / 2
    foco = s.get('foco_prof', 0.6)
    dx = (dx + par * (dep - foco)).astype(np.float32); dy = dy.astype(np.float32)
    Dx = cv2.remap(dx, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    Dy = cv2.remap(dy, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    fr = cv2.remap(img4, ((u - Dx) * K).astype(np.float32), ((v - Dy) * K).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    para_tela = lambda px, py: ((px - x0) / sc, (py - y0) / sc)
    esc = 1 / sc
    lagrimas(fr, t, para_tela, esc); moeda(fr, t, para_tela, esc)
    if cena.get('poeira', True): poeira(fr, t)
    if cena.get('chuva'): chuva(fr, t)
    fr = np.clip(fr.astype(np.float32) * VIN * np.array([0.97, 1.0, 1.04], np.float32), 0, 255).astype(np.uint8)
    for f in (cena.get('falas', []) if BALOES else []):
        if f['ini'] <= t <= f['fim'] + 0.25 and f['quem'] in cena.get('bocas', {}):
            desenha_balao(fr, f, t, para_tela(*cena['bocas'][f['quem']]))
    for c in cena.get('cartoes', []):
        if c['ini'] <= t <= c['fim']:
            a = min(1, (t - c['ini']) / 0.35)
            if c.get('escurece'): fr[:] = (fr * (1 - c['escurece'] * a)).astype(np.uint8)
            for l in c.get('linhas', []):
                texto_centro(fr, l['txt'], l['y'], l['tam'], tuple(l['cor']), a, l.get('fonte'))
    if so_teste: cv2.imwrite(saida.replace('.mp4', f'_t{t:05.2f}.jpg'), fr); continue
    ff.stdin.write(fr.tobytes())
    if n % 60 == 0: print(f'{t:5.1f}s', flush=True)
if ff: ff.stdin.close(); ff.wait()
print('ok', saida)
