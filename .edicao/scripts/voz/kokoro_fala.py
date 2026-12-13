# kokoro_fala.py — fala em português do Brasil com o Kokoro-82M (ONNX, Apache 2.0), na CPU.
# Sem o pacote phonemizer: o espeak-ng (que vem dentro do pacote espeakng_loader) é chamado direto
# por ctypes, com o mesmo pós-processamento do misaki (o G2P com que o Kokoro foi treinado).
#
# uso: python3 -I kokoro_fala.py <pasta_kokoro> <voz> <saida.wav> "texto" [--velocidade 1.0] [--pkgs <pasta>]
#   <pasta_kokoro>: kokoro-v1.0.onnx, voices-v1.0.bin e config.json (o vocabulário do kokoro-onnx)
#   vozes do Brasil: pf_dora (feminina), pm_alex e pm_santa (masculinas)
#   --pkgs: pasta onde o espeakng_loader foi instalado (pip install --no-deps --target)
# Precisa de numpy, scipy e onnxruntime (o Python do sistema já tem).
import sys, os, re, json, ctypes, argparse
import numpy as np
from scipy.io import wavfile

ap = argparse.ArgumentParser()
ap.add_argument('pasta'); ap.add_argument('voz'); ap.add_argument('saida'); ap.add_argument('texto')
ap.add_argument('--velocidade', type=float, default=1.0); ap.add_argument('--pkgs', default=None)
a = ap.parse_args()
if a.pkgs:
    sys.path.insert(0, a.pkgs)
import espeakng_loader
import onnxruntime as rt

lib = ctypes.cdll.LoadLibrary(espeakng_loader.get_library_path())
lib.espeak_Initialize.restype = ctypes.c_int
lib.espeak_Initialize.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_char_p, ctypes.c_int]
if lib.espeak_Initialize(0x02, 0, espeakng_loader.get_data_path().encode(), 0) <= 0:
    raise SystemExit('o espeak-ng não iniciou')
lib.espeak_SetVoiceByName.argtypes = [ctypes.c_char_p]
if lib.espeak_SetVoiceByName(b'pt-br') != 0:
    raise SystemExit('a voz pt-br do espeak-ng não foi encontrada')
lib.espeak_TextToPhonemes.restype = ctypes.c_char_p
lib.espeak_TextToPhonemes.argtypes = [ctypes.POINTER(ctypes.c_void_p), ctypes.c_int, ctypes.c_int]
MODO = 0x02 | 0x80 | (ord('^') << 8)   # IPA, com '^' ligando os fonemas de várias letras (como o misaki)


def fonemas_trecho(txt):
    buf = ctypes.create_string_buffer(txt.encode('utf-8'))
    p = ctypes.c_void_p(ctypes.addressof(buf)); partes = []
    while p.value:                      # cada chamada lê uma oração e avança o ponteiro
        r = lib.espeak_TextToPhonemes(ctypes.byref(p), 1, MODO)
        if r:
            partes.append(r.decode('utf-8').strip())
    return ' '.join(x for x in partes if x)


E2M = sorted({'a^ɪ': 'I', 'a^ʊ': 'W', 'd^z': 'ʣ', 'd^ʒ': 'ʤ', 'e^ɪ': 'A', 'o^ʊ': 'O', 'ə^ʊ': 'Q',
              's^s': 'S', 't^s': 'ʦ', 't^ʃ': 'ʧ', 'ɔ^ɪ': 'Y'}.items())
PONT = r'([;:,.!?¡¿—…"«»“”]+)'


def fonemas(texto):
    texto = texto.replace('...', '…')
    out = ''
    for pedaco in re.split(PONT, texto):       # a pontuação fica (o Kokoro usa para a entonação)
        if not pedaco.strip():
            continue
        if re.fullmatch(PONT, pedaco):
            out = out.rstrip() + pedaco + ' '
        else:
            out += fonemas_trecho(pedaco.strip()) + ' '
    out = re.sub(r'\([a-z\-]+\)', '', out)     # marcas de troca de idioma do espeak
    for velho, novo in E2M:
        out = out.replace(velho, novo)
    out = out.replace('^', '').replace('-', '')
    return re.sub(r'\s+', ' ', out).strip()


vocab = json.load(open(os.path.join(a.pasta, 'config.json'), encoding='utf-8'))['vocab']
voz = np.load(os.path.join(a.pasta, 'voices-v1.0.bin'))[a.voz]
sess = rt.InferenceSession(os.path.join(a.pasta, 'kokoro-v1.0.onnx'))
ps = fonemas(a.texto)
tok = [vocab[c] for c in ps if c in vocab]
fora = sorted({c for c in ps if c not in vocab})
if len(tok) > 510:
    raise SystemExit(f'texto longo demais ({len(tok)} fonemas; o máximo é 510): divida em frases')
audio = sess.run(None, {'tokens': np.array([[0, *tok, 0]], dtype=np.int64),
                        'style': voz[len(tok) - 1].astype(np.float32),
                        'speed': np.array([a.velocidade], dtype=np.float32)})[0]
wavfile.write(a.saida, 24000, (np.clip(audio, -1, 1) * 32767).astype(np.int16))
print(ps)
if fora:
    print('fonemas fora do vocabulário (ignorados):', ''.join(fora))
print(f'{len(audio) / 24000:.2f} s -> {a.saida}')
