# amplia 4x com o Real-ESRGAN x4plus (CPU, em blocos) e tira a profundidade com o Depth Anything V2 Small
import sys, time, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image
src, dst, pesos, dep = sys.argv[1:5]
torch.set_num_threads(4)
class RDB(nn.Module):
    def __init__(s, nf=64, gc=32):
        super().__init__()
        s.conv1 = nn.Conv2d(nf, gc, 3, 1, 1); s.conv2 = nn.Conv2d(nf + gc, gc, 3, 1, 1)
        s.conv3 = nn.Conv2d(nf + 2 * gc, gc, 3, 1, 1); s.conv4 = nn.Conv2d(nf + 3 * gc, gc, 3, 1, 1)
        s.conv5 = nn.Conv2d(nf + 4 * gc, nf, 3, 1, 1); s.l = nn.LeakyReLU(0.2, True)
    def forward(s, x):
        x1 = s.l(s.conv1(x)); x2 = s.l(s.conv2(torch.cat((x, x1), 1)))
        x3 = s.l(s.conv3(torch.cat((x, x1, x2), 1))); x4 = s.l(s.conv4(torch.cat((x, x1, x2, x3), 1)))
        return s.conv5(torch.cat((x, x1, x2, x3, x4), 1)) * 0.2 + x
class RRDB(nn.Module):
    def __init__(s, nf=64):
        super().__init__(); s.rdb1 = RDB(nf); s.rdb2 = RDB(nf); s.rdb3 = RDB(nf)
    def forward(s, x): return s.rdb3(s.rdb2(s.rdb1(x))) * 0.2 + x
class RRDBNet(nn.Module):
    def __init__(s, nf=64, nb=23):
        super().__init__()
        s.conv_first = nn.Conv2d(3, nf, 3, 1, 1); s.body = nn.Sequential(*[RRDB(nf) for _ in range(nb)])
        s.conv_body = nn.Conv2d(nf, nf, 3, 1, 1); s.conv_up1 = nn.Conv2d(nf, nf, 3, 1, 1)
        s.conv_up2 = nn.Conv2d(nf, nf, 3, 1, 1); s.conv_hr = nn.Conv2d(nf, nf, 3, 1, 1)
        s.conv_last = nn.Conv2d(nf, 3, 3, 1, 1); s.l = nn.LeakyReLU(0.2, True)
    def forward(s, x):
        f = s.conv_first(x); f = f + s.conv_body(s.body(f))
        f = s.l(s.conv_up1(F.interpolate(f, scale_factor=2, mode='nearest')))
        f = s.l(s.conv_up2(F.interpolate(f, scale_factor=2, mode='nearest')))
        return s.conv_last(s.l(s.conv_hr(f)))
net = RRDBNet(); sd = torch.load(pesos, map_location='cpu', weights_only=True)
net.load_state_dict(sd.get('params_ema', sd.get('params', sd))); net.eval()
pim = Image.open(src).convert('RGB'); im = np.array(pim); H, W = im.shape[:2]
x = torch.from_numpy(im.astype(np.float32) / 255.).permute(2, 0, 1)[None]
T, P = 192, 16; out = torch.zeros(1, 3, H * 4, W * 4); t0 = time.time()
with torch.inference_mode():
    for y in range(0, H, T):
        for xx in range(0, W, T):
            y0, x0 = max(0, y - P), max(0, xx - P); y1, x1 = min(H, y + T + P), min(W, xx + T + P)
            o = net(x[:, :, y0:y1, x0:x1])
            oy, ox = (y - y0) * 4, (xx - x0) * 4; h, w = min(T, H - y) * 4, min(T, W - xx) * 4
            out[:, :, y * 4:y * 4 + h, xx * 4:xx * 4 + w] = o[:, :, oy:oy + h, ox:ox + w]
        print(f'linha {y} ok ({time.time() - t0:.0f}s)', flush=True)
o = (out[0].clamp(0, 1).permute(1, 2, 0).numpy() * 255).round().astype(np.uint8)
Image.fromarray(o).save(dst); print('ampliada', o.shape, f'{time.time() - t0:.0f}s')
from transformers import pipeline
pipe = pipeline('depth-estimation', model='depth-anything/Depth-Anything-V2-Small-hf', device='cpu')
r = pipe(pim.resize((W * 2, H * 2), Image.BICUBIC))
d = np.array(r['predicted_depth'], dtype=np.float32).squeeze()
d = F.interpolate(torch.from_numpy(d)[None, None], size=(H, W), mode='bicubic', align_corners=False)[0, 0].numpy(); d = (d - d.min()) / (d.max() - d.min())
np.save(dep, d); Image.fromarray((d.clip(0, 1) * 255).astype(np.uint8)).save(dep.replace('.npy', '.png')); print('profundidade ok')
