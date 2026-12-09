# Transcreve a fala (ou o canto) do vídeo de exemplo, com o tempo de cada palavra.
# Base: voz/tw_v.py (mesmo modelo e mesmo formato de saída), com o idioma e os nomes próprios como parâmetros.
#
# uso: python3 -I transcreve.py <audio16k.raw> <saida.json> [--idioma pt] [--prompt "nomes, gírias"] [--modelo small]
#   <audio16k.raw>: float32, 16 kHz, mono
#     ffmpeg -i video.mp4 -map 0:a:0 -ac 1 -ar 16000 -f f32le audio16k.raw
#   vídeo em inglês: --idioma en (a tradução vai na ficha, feita pelo Claude)
#
# Armadilhas:
# - O prompt só ajuda com nomes que aparecem de verdade. Palavras comuns viram "alucinação": no vídeo da panela,
#   com "panela, fogão" no prompt, o Whisper escreveu "fogão, fogão, fogão…" por 12 s de canto. Sem prompt, saiu certo.
# - Música por baixo (ou canto) piora a transcrição: conferir com a legenda queimada na folha de contato.
# - Trecho só instrumental pode sair com texto inventado: a ficha usa a transcrição como guia, não como verdade.
import json, sys, argparse
import numpy as np
from faster_whisper import WhisperModel

ap = argparse.ArgumentParser()
ap.add_argument('audio'); ap.add_argument('saida')
ap.add_argument('--idioma', default='pt')
ap.add_argument('--prompt', default=None)
ap.add_argument('--modelo', default='small')
a = ap.parse_args()

m = WhisperModel(a.modelo, device='cpu', compute_type='int8')
au = np.fromfile(a.audio, dtype=np.float32)
segs, info = m.transcribe(au, language=a.idioma, word_timestamps=True,
                          condition_on_previous_text=False, initial_prompt=a.prompt)
res = []
for s in segs:
    res.append({'ini': round(s.start, 2), 'fim': round(s.end, 2), 'texto': s.text.strip(),
                'palavras': [{'w': w.word.strip(), 'ini': round(w.start, 2), 'fim': round(w.end, 2),
                              'p': round(w.probability, 2)} for w in (s.words or [])]})
    print(f"{s.start:6.2f}-{s.end:6.2f} {s.text.strip()}", flush=True)
json.dump(res, open(a.saida, 'w'), ensure_ascii=False, indent=1)
print(f"[{len(res)} frases, {len(au)/16000:.1f} s de áudio]", flush=True)
