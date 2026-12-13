# gera.py — imagens com FLUX.2 Klein 4B (Apache 2.0) só na CPU, sem placa de vídeo.
#
# Roda em duas fases, cada uma num processo, para caber em ~15 GB de RAM:
#   1) texto : carrega só o codificador de texto (Qwen3, ~8 GB), grava o prompt codificado (.pt) e sai.
#   2) imagem: carrega só o transformer (~7,8 GB) e o VAE, e gera as imagens com as referências.
#
# Uso (Python do ambiente com torch; os pacotes extras ficam numa pasta à parte):
#   FLUX_PKGS=<pasta com diffusers/accelerate> python -I gera.py texto  plano.json
#   FLUX_PKGS=<pasta com diffusers/accelerate> python -I gera.py imagem plano.json
#
# plano.json:
#   {"modelo": "<pasta do snapshot do FLUX.2-klein-4B>", "pasta": "<pasta de saída>",
#    "imagens": [{"nome": "z01", "prompt": "...", "refs": ["ref1.png", "ref2.png"],
#                 "largura": 768, "altura": 1344, "passos": 4, "semente": 7}]}
#
# Armadilhas:
# - Sem o accelerate, o diffusers cria o modelo em float32 antes de carregar os pesos (~16 GB) e estoura a RAM.
# - Referência acima de 1 MP é reduzida para 1 MP pelo próprio pipeline; cada referência entra na
#   sequência em todos os passos, então referência grande deixa cada passo bem mais lento. Use recortes de ~0,3 MP.
# - Largura e altura em múltiplos de 16.
# - "imagem 1" no prompt = a primeira referência da lista ("image 1" em inglês funciona melhor).
import sys, os, json, time

if os.environ.get('FLUX_PKGS'):
    sys.path.insert(0, os.environ['FLUX_PKGS'])

import torch
from PIL import Image
from diffusers import Flux2KleinPipeline

torch.set_num_threads(int(os.environ.get('FLUX_THREADS', os.cpu_count() or 4)))
DT = torch.bfloat16


def fase_texto(plano):
    t = time.time()
    pipe = Flux2KleinPipeline.from_pretrained(plano['modelo'], transformer=None, vae=None, torch_dtype=DT)
    print(f'codificador de texto carregado em {time.time() - t:.0f}s', flush=True)
    for im in plano['imagens']:
        saida = os.path.join(plano['pasta'], im['nome'] + '_texto.pt')
        msgs = [{'role': 'user', 'content': im['prompt']}]
        txt = pipe.tokenizer.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)
        n = len(pipe.tokenizer(txt)['input_ids'])
        if n > 512:
            print(f'AVISO {im["nome"]}: prompt com {n} tokens, o que passar de 512 é cortado', flush=True)
        t = time.time()
        with torch.inference_mode():
            emb, _ = pipe.encode_prompt(prompt=im['prompt'], device='cpu')
        torch.save(emb.clone(), saida)
        print(f'{im["nome"]}: {n} tokens, codificado em {time.time() - t:.1f}s -> {saida}', flush=True)


def fase_imagem(plano):
    t = time.time()
    pipe = Flux2KleinPipeline.from_pretrained(plano['modelo'], text_encoder=None, tokenizer=None, torch_dtype=DT)
    print(f'transformer e VAE carregados em {time.time() - t:.0f}s', flush=True)

    # cronômetro da codificação das referências pelo VAE
    orig = pipe.prepare_image_latents
    def cronometra(*a, **k):
        t0 = time.time(); r = orig(*a, **k)
        print(f'  referências codificadas em {time.time() - t0:.1f}s ({r[0].shape[1]} tokens)', flush=True)
        return r
    pipe.prepare_image_latents = cronometra

    for im in plano['imagens']:
        saida = os.path.join(plano['pasta'], im['nome'] + '.png')
        if os.path.exists(saida):
            print(f'{im["nome"]}: já existe, pulei (nunca sobrescrevo)', flush=True)
            continue
        emb = torch.load(os.path.join(plano['pasta'], im['nome'] + '_texto.pt'))
        refs = [Image.open(r).convert('RGB') for r in im.get('refs', [])] or None
        W, H = im.get('largura', 768), im.get('altura', 1344)
        print(f'{im["nome"]}: {W}x{H}, {im.get("passos", 4)} passos, semente {im.get("semente", 0)}, '
              f'{len(refs or [])} referência(s), {(W // 16) * (H // 16)} tokens de imagem', flush=True)
        marcas = []
        def passo(p, i, ts, kw):
            marcas.append(time.time())
            ant = marcas[-2] if len(marcas) > 1 else t0
            print(f'  passo {i + 1}: {marcas[-1] - ant:.1f}s', flush=True)
            return kw
        t0 = time.time()
        img = pipe(image=refs, prompt_embeds=emb, width=W, height=H,
                   num_inference_steps=im.get('passos', 4), guidance_scale=1.0,
                   generator=torch.Generator('cpu').manual_seed(im.get('semente', 0)),
                   callback_on_step_end=passo).images[0]
        fim = time.time()
        img.save(saida)
        print(f'  VAE (decodificar): {fim - marcas[-1]:.1f}s | total da imagem: {fim - t0:.0f}s -> {saida}', flush=True)


if __name__ == '__main__':
    fase, arq = sys.argv[1], sys.argv[2]
    plano = json.load(open(arq, encoding='utf-8'))
    os.makedirs(plano['pasta'], exist_ok=True)
    {'texto': fase_texto, 'imagem': fase_imagem}[fase](plano)
