# Para a prévia: amplia 2x (Lanczos, rápido) e tira a profundidade (Depth Anything V2 Small), sem o Real-ESRGAN.
# Uso: python -I profundidade.py <pasta_imagens> <nome> [<nome> ...]  -> <nome>_x2.png e <nome>_prof.npy/.png
import sys, os, time, numpy as np, torch, torch.nn.functional as F
from PIL import Image
from transformers import pipeline
torch.set_num_threads(int(os.environ.get('FIOS', '4')))
pasta, nomes = sys.argv[1], sys.argv[2:]
pipe = pipeline('depth-estimation', model='depth-anything/Depth-Anything-V2-Small-hf', device='cpu')
for n in nomes:
    t0 = time.time(); src = os.path.join(pasta, n + '.png')
    pim = Image.open(src).convert('RGB'); W, H = pim.size
    x2 = os.path.join(pasta, n + '_x2.png')
    if not os.path.exists(x2): pim.resize((W * 2, H * 2), Image.LANCZOS).save(x2)
    dep = os.path.join(pasta, n + '_prof.npy')
    if not os.path.exists(dep):
        r = pipe(pim.resize((W * 2, H * 2), Image.BICUBIC))
        d = np.array(r['predicted_depth'], dtype=np.float32).squeeze()
        d = F.interpolate(torch.from_numpy(d)[None, None], size=(H, W), mode='bicubic', align_corners=False)[0, 0].numpy()
        d = (d - d.min()) / (d.max() - d.min())
        np.save(dep, d); Image.fromarray((d.clip(0, 1) * 255).astype(np.uint8)).save(dep.replace('.npy', '.png'))
    print(n, 'ok', f'{time.time() - t0:.1f}s', flush=True)
