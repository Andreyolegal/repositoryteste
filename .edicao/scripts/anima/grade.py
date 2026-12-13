# Desenha uma grade com coordenadas (pixels da imagem original) para achar bocas e corpos.
# Uso: python3 -I grade.py <imagem> <saida.jpg> [passo=64] [escala=0.5] [x0 y0 x1 y1 para recortar]
import sys
from PIL import Image, ImageDraw
src, dst = sys.argv[1], sys.argv[2]
passo = int(sys.argv[3]) if len(sys.argv) > 3 else 64
esc = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
im = Image.open(src).convert('RGB')
ox = oy = 0
if len(sys.argv) > 8:
    x0, y0, x1, y1 = map(int, sys.argv[5:9]); im = im.crop((x0, y0, x1, y1)); ox, oy = x0, y0
W, H = im.size
im = im.resize((int(W * esc), int(H * esc)), Image.LANCZOS); d = ImageDraw.Draw(im)
gx = (ox // passo + 1) * passo
for x in range(gx - passo, ox + W + 1, passo):
    if x < ox: continue
    X = (x - ox) * esc; d.line([(X, 0), (X, im.size[1])], fill=(255, 255, 0), width=1); d.text((X + 2, 2), str(x), fill=(255, 255, 0))
gy = (oy // passo + 1) * passo
for y in range(gy - passo, oy + H + 1, passo):
    if y < oy: continue
    Y = (y - oy) * esc; d.line([(0, Y), (im.size[0], Y)], fill=(0, 255, 255), width=1); d.text((2, Y + 2), str(y), fill=(0, 255, 255))
im.save(dst, quality=88)
