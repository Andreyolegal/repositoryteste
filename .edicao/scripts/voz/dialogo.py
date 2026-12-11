# Gera um diálogo com o Chatterbox: cada fala com a voz do personagem, sem o silêncio das pontas,
# e monta a faixa com as pausas (dialogo_bruto.wav, 24 kHz) e o segmentos.json.
# uso: <venv>/bin/python -I dialogo.py <falas.json> <pasta_saida> [--so 3,7] [--so-montar]
#   falas.json: {"vozes": {"<quem>": {"ref": wav|null, "exag": 0.5, "cfg": 0.5}}, "gap": 0.15,
#                "falas": [{"i", "quem", "legenda", "falado", "pausa"?, "exag"?, "cfg"?, "seed"?}]}
#   --so 3,7: gera de novo só essas falas (as outras ficam como estão); --so-montar: só monta a faixa
# Armadilhas: a voz de referência só pode ser de quem autorizou; cada geração tem até ~40 s;
#   frase muito curta às vezes sai com som estranho: conferir pelo Whisper e trocar a "seed".
import sys, json, os, argparse, time
import numpy as np, soundfile as sf
ap = argparse.ArgumentParser(); ap.add_argument('falas'); ap.add_argument('saida')
ap.add_argument('--so', default=None); ap.add_argument('--so-montar', action='store_true')
a = ap.parse_args()
cfg = json.load(open(a.falas, encoding='utf-8')); os.makedirs(a.saida, exist_ok=True)
so = {int(x) for x in a.so.split(',')} if a.so else None
SR = 24000
if not a.so_montar:
    import torch, librosa
    torch.set_num_threads(4)
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    m = ChatterboxMultilingualTTS.from_pretrained(device='cpu'); SR = m.sr
    t_tot = 0
    for f in cfg['falas']:
        if so and f['i'] not in so: continue
        v = cfg['vozes'][f['quem']]
        torch.manual_seed(f.get('seed', 0)); t = time.time()
        w = m.generate(f['falado'], language_id='pt', audio_prompt_path=v['ref'],
                       exaggeration=f.get('exag', v['exag']), cfg_weight=f.get('cfg', v['cfg']))
        w = w.squeeze().numpy()
        w, _ = librosa.effects.trim(w, top_db=38)
        w = np.concatenate([np.zeros(int(0.03*SR)), w, np.zeros(int(0.05*SR))])
        sf.write(f"{a.saida}/f{f['i']:02d}.wav", w, SR)
        dt = time.time() - t; t_tot += dt
        print(f"f{f['i']:02d} {f['quem']:8s} {len(w)/SR:4.1f} s em {dt:3.0f} s  {f['legenda']}", flush=True)
    print(f'geração: {t_tot:.0f} s', flush=True)
# monta a faixa
pedacos, segs, t = [], [], 0.0
for f in cfg['falas']:
    w, sr = sf.read(f"{a.saida}/f{f['i']:02d}.wav"); assert sr == SR
    segs.append({'i': f['i'], 'quem': f['quem'], 'legenda': f['legenda'], 'ini': round(t, 3), 'fim': round(t + len(w)/SR, 3)})
    g = cfg.get('gap', 0.15) + f.get('pausa', 0)
    pedacos += [w, np.zeros(int(g*SR))]; t += len(w)/SR + g
sf.write(f'{a.saida}/dialogo_bruto.wav', np.concatenate(pedacos), SR)
json.dump(segs, open(f'{a.saida}/segmentos.json', 'w'), ensure_ascii=False, indent=1)
print(f'faixa: {t:.1f} s, {len(segs)} falas', flush=True)
