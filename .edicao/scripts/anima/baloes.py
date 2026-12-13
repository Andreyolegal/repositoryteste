# tira os balões queimados com o LaMa (recorte 512 nativo, sem redimensionar)
import cv2, numpy as np, sys, onnxruntime as ort
src, dst, lama = sys.argv[1], sys.argv[2], sys.argv[3]
im = cv2.imread(src); H, W = im.shape[:2]
lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.int16)
mask = np.zeros((H, W), np.uint8)
for (x0, y0, x1, y1) in [(300, 75, 605, 252), (525, 25, 785, 142)]:
    roi = im[y0:y1, x0:x1].astype(np.int16)
    b, g, r = roi[..., 0], roi[..., 1], roi[..., 2]
    creme = ((r > 205) & (g > 200) & (b > 170) & (r - b > 8) & (r - b < 60)).astype(np.uint8)
    n, cc, st, _ = cv2.connectedComponentsWithStats(creme)
    k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
    m = (cc == k).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    f = np.zeros_like(m); cv2.drawContours(f, cs, -1, 1, -1)
    mask[y0:y1, x0:x1] |= f
mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13)))
# pontas das caudas (o contorno escuro sobra fora do creme)
cv2.line(mask, (684, 102), (752, 140), 1, 9); cv2.circle(mask, (509, 246), 7, 1, -1)
cv2.imwrite(dst.replace('.png', '_mask.png'), mask * 255)
cx0, cy0 = 290, 0
crop = im[cy0:cy0 + 512, cx0:cx0 + 512]; mc = mask[cy0:cy0 + 512, cx0:cx0 + 512].astype(np.float32)
so = ort.SessionOptions(); so.intra_op_num_threads = 4
S = ort.InferenceSession(lama, so, providers=['CPUExecutionProvider'])
x = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.
x = x * (1 - mc[..., None])
out = S.run(None, {'image': x.transpose(2, 0, 1)[None], 'mask': mc[None, None]})[0][0].transpose(1, 2, 0)
out = cv2.cvtColor(np.clip(out, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR)
a = np.maximum(cv2.GaussianBlur(mc, (0, 0), 1.5), mc)[..., None]
res = im.copy(); res[cy0:cy0 + 512, cx0:cx0 + 512] = (out * a + crop * (1 - a)).astype(np.uint8)
cv2.imwrite(dst, res); print('balões removidos', int(mask.sum()), 'px')
