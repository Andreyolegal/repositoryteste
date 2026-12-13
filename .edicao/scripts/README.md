# Scripts do fluxo de edição

Estes são scripts que já funcionaram em vídeos de verdade. Antes, ficavam só na pasta temporária da sessão. Foram guardados aqui em 08/12/2026, e só os caminhos mudaram. O motor passou num teste de regressão: o vídeo da corrida do Yago saiu com quadros idênticos aos do original, inclusive simulando uma sessão nova.

**Regra:** para um vídeo novo, copie os arquivos para a pasta do vídeo e adapte a cópia. O motor e os scripts daqui só mudam com pedido da pessoa, e cada mudança passa por um teste de regressão (os mesmos quadros e o mesmo áudio de antes).

## Mapa
| Pasta / arquivo | O que faz | Etapa |
|---|---|---|
| `estado.py` | Lê e muda o estado de cada vídeo (`.edicao/videos/<slug>/projeto.json`). Comandos: `lista`, `novo <slug>`, `<slug> status`, `<slug> <bloco>`, `--item`, `--set`, `--etapa`, `--pendencia`, `--resolver` e `--gravar-bloco`; `estado.py ajuda` mostra o uso. O `status` avisa quando uma etapa ficou desatualizada, quando um arquivo de trabalho sumiu e quando há pendência aberta. Nos scripts: `import estado; estado.gravar_bloco(slug, 'ficha', dados)`. Escrito e testado em 09/12/2026. | todas |
| `motor/cidade_neon.py` | Motor do estilo cidade neon (1080×1920, 30 fps, Python/PIL). Tem a cidade 3D com a torre, a legenda acumulando palavra por palavra, os cards, o planeta-mapa, o mascote, os rastros e as funções de curva. | /montar |
| `exemplo-corrida-yago/cena_corrida.py` | O "roteiro visual" do último vídeo da série. Lê o motor até a linha `# ---------- roteiro visual ----------`, alinha as palavras ao texto do roteiro, define as âncoras, a gameplay e as cenas, e desenha cada quadro (`frame(fi)`). | /montar (e /cenas: `BOX`, `seq`) |
| `exemplo-corrida-yago/prev.py` | Folha de contato em tempos escolhidos (`python3 prev.py 0.5,3,12.4`). | /montar |
| `exemplo-corrida-yago/render_cor.py` | Renderiza em 4 partes paralelas e junta com a voz. Também faz a trilha e os efeitos e mixa tudo. Com `K4=1` amplia para 4K. | /montar, /som |
| `exemplo-corrida-yago/capa_cor.py` | Capa 1080×1920, com a folha dos cortes 4:5 e 3:4. | /entrega |
| `exemplo-corrida-yago/texto.txt` | O texto da legenda daquele vídeo (formato que o `cena_*.py` lê). | — |
| `voz/narra.py` | Narração com o Piper: pares (legenda, falado) por frase, pausas, filtro e loudnorm. Grava `narracao.wav` e `segmentos.json` e escreve `../texto.txt`. | /narracao |
| `voz/tw_v.py` | Transcrição com tempo por palavra (faster-whisper `small`, int8, CPU), com `initial_prompt` de nomes próprios. Recebe o áudio em float32 16 kHz mono (`.raw`). | /narracao, /engenhariareversa |
| `voz/dialogo.py` | Diálogo com o Chatterbox (vídeo com personagens): gera cada fala com a voz do personagem, a partir do `falas.json` (vozes, falas, pausas, `seed`), e monta a faixa com as pausas. `--so 3,7` gera de novo só essas falas. Roda no ambiente do Chatterbox (`<venv>/bin/python -I`); a voz de referência só pode ser de quem autorizou. | /narracao |
| `voz/confere_falas.py` | Confere cada fala pelo Whisper, sem prompt: o que ele entendeu, as palavras incertas, as pausas longas e a sobra de som no fim. Grava o tempo das palavras em `palavras.json`. O Whisper escreve "Pera" como "Espera", "Ô" como "ou" e "pro" como "para o", e isso não é erro de pronúncia. | /narracao |
| `voz/fecha_dialogo.py` | Fecha o diálogo: corta a sobra de som no fim das falas (vem junto com o aviso "forcing EOS token"), nivela o volume das vozes, aplica a velocidade (`--tempo humilde=1.08`), passa o filtro e o loudnorm em duas passadas e grava `narracao.wav` (48 kHz), `segmentos.json` e `narr.json` (as palavras com a grafia da legenda). Quando o Chatterbox inventa fala depois da frase (o Whisper ouve palavras a mais), corte a lista daquela fala no `palavras.json` na última palavra certa e rode de novo: ele corta o resto. | /narracao |
| `voz/kokoro_fala.py` | Fala um texto com o Kokoro-82M (ONNX, Apache 2.0) na CPU, em segundos: vozes `pf_dora` (feminina), `pm_alex` e `pm_santa` (masculinas) em português. Fonemas pelo espeak-ng (`espeakng_loader`, via ctypes), sem o pacote `kokoro_onnx`. Uso: `python3 -I kokoro_fala.py <pasta_kokoro> <voz> <saida.wav> "texto" [--velocidade 1.0] [--pkgs <pasta>]`. Serve de voz de referência para o Chatterbox (personagem de ficção sem copiar ninguém): a Bia saiu da Dora com +2,5 semitons (`librosa.effects.pitch_shift`). | /narracao |
| `som/fin.sh` | Leva a mixagem a −14 LUFS e pico de −1,2 dBTP (limitador, depois loudnorm em duas passadas) e junta o áudio ao vídeo sem reencodar a imagem. | /som |
| `limpeza/nitido.py` | Acha a faixa nítida de cada trecho do vídeo de exemplo (Laplaciano por linha). | /engenhariareversa, /cenas |
| `limpeza/bordas.py` | Mede as bordas das barras borradas e a nitidez quadro a quadro, e grava `bordas.json`. | /engenhariareversa |
| `limpeza/limpa_aj.py` + `temporal_aj.py` | Apagam a legenda queimada com o fundo real de quadros vizinhos (alinhados por homografia). Só o que nunca aparece limpo vai para inpainting. | /cenas |
| `limpeza/lama_clean.py` | Apaga com o LaMa (IA), sem borrão. O modelo fica em `LAMA_ONNX`. | /cenas |
| `anima/baloes.py` | Tira balões de fala queimados numa imagem (máscara pela cor creme e LaMa num recorte de 512 px, sem redimensionar). As caudas dos balões têm contorno escuro fora do creme: marque à mão. | /cenas (imagem parada) |
| `anima/amplia.py` | Amplia a imagem 4x com o Real-ESRGAN x4plus e tira a profundidade com o Depth Anything V2 Small. Tudo em CPU (cerca de 2 min), no ambiente do Chatterbox (tem PyTorch e transformers). Os pesos ficam em `<scratchpad>/modelos/`; o modelo de profundidade baixa com `HF_HUB_DISABLE_XET=1`. | /cenas (imagem parada) |
| `anima/anima.py` | Anima uma imagem parada em 2.5D, sem IA de vídeo e sem GPU, a partir de um JSON (exemplo: `anima/exemplo-cena-termino.json`): tomadas com cortes secos, paralaxe pela profundidade, deformações locais (soluço, respiração, braço, flores, queixo falando), lágrimas, moeda, poeira no ar, balões no estilo da imagem e cartões. `SO_TESTE=1` grava só os `quadros_teste` em JPG. Prévia de 1080x1920 e 26 s em cerca de 1,5 min. Opcionais (o padrão mantém o antigo, conferido quadro a quadro): `"baloes": false` (vídeo sem balões; o queixo continua mexendo pelas `falas`), `"poeira": false` e `"chuva": {"ini", "fim", "gotas", "vel", "inclina"}`. | /cenas, /montar |
| `anima/monta.py` | Monta o vídeo animado inteiro a partir de um plano de tomadas (`anima/exemplo-plano-manobrista.json`): uma imagem por tomada, cortes em quadro inteiro (`q0`/`q1` a 30 fps, sem buraco entre tomadas), câmera `de`→`ate` ou várias `tomadas`, paralaxe, `corpo` (respiração e balanço), `fala` (boca e largura: o queixo mexe só quando a voz daquela pessoa sai, pelo `narr.json`), chuva, poeira, lágrimas e cartões. Modos: `json`, `teste` (folha com início, meio e fim de cada tomada), `clipes` (`--paralelo 4`; confere o número de quadros) e `junta` (junta e põe a voz; recusa sobrescrever). `--4k` usa as imagens `_x4`. 26 tomadas e 88 s em 1080: cerca de 3 min. | /cenas, /montar |
| `anima/profundidade.py` | Para a prévia: amplia 2x (Lanczos) e tira a profundidade (Depth Anything V2 Small) de cada imagem, cerca de 4 s cada. O Real-ESRGAN fica para o 4K. | /cenas |
| `anima/falas_de_palavras.py` | Junta as palavras do `narr.json` em trechos de fala por personagem (pausa maior que 0,22 s separa), no tempo da tomada. Usado pelo `monta.py`. | /cenas |
| `anima/grade.py`, `anima/prof_em.py`, `anima/poe.py` | Ajudantes do plano: grade com coordenadas para achar boca e corpo (com recorte e zoom), profundidade em pontos (para o `prof_min` e o `foco`) e troca de campos de uma tomada no plano. | /cenas |
| `flux/gera.py` (+ `flux/exemplo-plano.json`) | Gera imagens de IA aqui mesmo, na CPU, sem placa de vídeo e sem créditos, com o FLUX.2 Klein 4B (Apache 2.0, uso comercial liberado; o 9B não é comercial). Roda em duas fases, em processos separados, para caber em 15 GB: `texto` (só o codificador Qwen3) e `imagem` (transformer e VAE), com recortes de referência dos personagens ("image 1", "image 2" no prompt). Testado em 13/12 com 768×1344, 4 passos e 2 referências de ~0,3 MP: ~44 s por passo e 3,3 min por imagem. Roda no ambiente do Chatterbox, com `FLUX_PKGS` apontando para a pasta com diffusers 0.43, accelerate, psutil e pyyaml. | /imagens |
| `limpeza/limpa_hulk.py` + `limpa_hulk2.py` | Limpeza fina: máscara justa só nas letras, com o LaMa em janelas de 512 px na resolução nativa. | /cenas |
| `reversa/transcreve.py` | Transcrição com tempo por palavra, como o `tw_v.py`, mas com `--idioma` e `--prompt` como parâmetros (o `tw_v.py` tem o português e os nomes do GTA fixos no código). Grava também a confiança de cada palavra. Escrito em 09/12/2026 (panela_pressao). | /engenhariareversa |
| `reversa/cortes.py` | Cortes do original pela diferença entre quadros vizinhos (HSV), com limiar relativo aos vizinhos. Separa flash, corte com transição e transição gradual, e lista os "quase" para conferir. Grava `cortes.json` com os cortes, os trechos, os quadros "não usar" e o score de cada quadro. Escrito em 09/12/2026: 54 cortes conferidos na folha, nenhum corte de cena perdido. | /engenhariareversa, /cenas |
| `reversa/folha.py` | Folhas de contato: `trechos` (o quadro do meio de cada trecho, numerado), `cortes` (antes e depois de cada corte, flashes, transições e os "quase") e `tempos` (quadros em tempos escolhidos). Escrito em 09/12/2026. | /engenhariareversa, /cenas |
| `reversa/nitidez.py` | Nitidez de cada quadro (quadros borrados e escuros por trecho), faixa de detalhe por trecho (mesmo método do `nitido.py`, com resultado idêntico no vídeo da corrida: 0 px de diferença nos 17 trechos) e as barras de verdade (borda reta, como no `bordas.py`), com a `area_util`. Escrito em 09/12/2026. | /engenhariareversa, /cenas |
| `reversa/textos.py` | `marcas`: logo ou marca d'água fixa (pixels iguais em cenas diferentes), com a caixa e os trechos em que aparece. `legendas`: legenda queimada numa faixa (letras da cor dada com contorno escuro), com início, fim, caixa e uma folha para o Claude ler. Escrito em 09/12/2026: achou o logo do canal e 86 legendas sem erro. | /engenhariareversa, /cenas |

## Como um vídeo novo usa isso
1. Crie a pasta do vídeo na pasta temporária (`<scratchpad>/<slug>/`). Copie `exemplo-corrida-yago/*` para ela e `voz/*` para `<scratchpad>/<slug>/voz/`. O `narra.py` roda de dentro de `voz/` e grava o `texto.txt` na pasta de cima, que é onde o `cena_*.py` procura. O caminho da voz do Piper vai em `PIPER_VOZ`.
2. Renomeie para `cena_<slug>.py`, `render_<slug>.py` e `capa_<slug>.py`, e troque o nome `cena_corrida.py` dentro de `render_*.py`, `prev.py` e `capa_*.py`.
3. No `cena_<slug>.py`, troque só o que é do vídeo: `EXP`, `KEY`, as âncoras `wt('…')`, `FD` e `BOX` (a gameplay), as cenas e os cards. Os `src.replace(...)` do começo são ajustes de texto que aquele vídeo fez no motor. Mantenha ou tire conforme o vídeo, e confira o `assert`.
4. Quando o vídeo for aprovado, guarde o `cena_<slug>.py` final em `.edicao/videos/<slug>/` (no repositório). É o que permite refazer o vídeo numa sessão nova.

## Engenharia reversa (o vídeo de exemplo)
Tudo vai para `<scratchpad>/<slug>/exemplo/` (`E` abaixo), e os scripts rodam daqui com `python3 -I`, porque o vídeo baixado é dado de fora.
```bash
R=.edicao/scripts/reversa
mkdir -p $E/quadros $E/folhas
ffmpeg -i video.mp4 -map 0:v:0 -q:v 2 -start_number 0 $E/quadros/%05d.jpg     # VFR: acrescente -vf fps=30
ffmpeg -i video.mp4 -map 0:a:0 -ac 1 -ar 16000 -f f32le $E/audio16k.raw
python3 -I $R/transcreve.py $E/audio16k.raw $E/transcricao.json --idioma pt    # inglês: --idioma en
python3 -I $R/cortes.py $E/quadros $E/cortes.json --fps 30
python3 -I $R/folha.py cortes $E/quadros $E/cortes.json $E/folhas/conf_cortes   # conferir o limiar a olho
python3 -I $R/folha.py trechos $E/quadros $E/cortes.json $E/folhas/trechos
python3 -I $R/nitidez.py $E/quadros $E/cortes.json $E/nitidez.json
python3 -I $R/textos.py marcas $E/quadros $E/cortes.json $E/marcas.json
python3 -I $R/textos.py legendas $E/quadros $E/legendas.json --faixa 650:718 --cor amarelo   # a faixa sai da folha de trechos
```
Tempos no vídeo da panela (132 s, 720p, 3.961 quadros):

| Script | Tempo |
|---|---|
| `cortes.py` | 9 s |
| `textos.py legendas` | 10 s |
| `textos.py marcas` | 3 s |
| `folha.py` | 1 a 2 s |
| `nitidez.py` | 55 s |
| transcrição | 50 s |

O `nitidez.py` dá o mesmo resultado quando roda de novo.

## Armadilhas conhecidas

- **Animação 2.5D (`anima.py`):** os balões ficam abaixo do rosto, com o rabicho subindo até a boca; acima da cabeça eles cobrem os olhos nos closes. As máscaras do corpo levam `prof_min` (só o que está na frente), senão a parede atrás balança junto. Os mapas do `cv2.remap` precisam ser `float32`.
- **Vídeo animado inteiro (`monta.py`):** o `prof_min` de cada corpo vem da profundidade medida (`prof_em.py`), não de um número fixo: o Depth Anything dá valores relativos, e um objeto desfocado perto da câmera (ombro, pilar) empurra o personagem para 0,2. Boca aberta no desenho (susto, grito) aceita `dy` positivo de 4 a 6 px; boca fechada, 0,07 x a largura. Letra falsa ou emblema na imagem do FLUX sai com `cv2.inpaint` (Telea) numa cópia nova (`_limpo`), sem mexer na original.
- **FLUX na CPU (`flux/gera.py`):** sem o `accelerate`, o diffusers monta o modelo em float32 (~16 GB) antes de carregar os pesos e estoura a RAM. Uma vez o `snapshot_download` deixou o VAE sem o link na pasta do snapshot (o arquivo estava em `blobs/`): confira `vae/diffusion_pytorch_model.safetensors` antes de rodar. Cada referência entra na conta de todos os passos: recorte de ~0,3 MP por personagem. Placa ou letreiro no cenário sai com letras falsas: peça "sem texto" e confira.
- **Âncoras:** `wt('palavra')` devolve `None` quando a palavra mudou no roteiro. Um `None` quebra o tempo de um card ou o filtro de som. Confira todas depois de cada narração nova.
- **Tempos das palavras:** saem do áudio, mas o texto da legenda sai sempre do roteiro (difflib). Palavra que a transcrição não pegou ganha tempo interpolado. Use `EXP` para palavras que a transcrição junta ou separa ("para" → "pra").
- **Duração:** `DUR` = voz + 3,2 s de final. A voz precisa de pelo menos ~58 s para o vídeo passar de 60 s.
- **4K:** `scale=2160:3840:flags=lanczos,cas=0.35`, H.264 CRF 18 com `-maxrate 11M`, para ficar abaixo de 100 MB (limite do GitHub).
- **Som:** a voz é estendida com silêncio (`apad`) até o fim antes do ducking, e há fade de 0,8 s no fim. Sem isso, a trilha some ou corta nos últimos segundos.
- **Pasta:** `prev.py`, `render_*.py` e `capa_*.py` dão `exec` no `cena_*.py` da pasta atual, então rode-os de dentro da pasta do vídeo.
- **fin.sh** grava `mix_lim.wav` e `mix_final.wav` na pasta atual.
- **Transcrição com prompt:** só ponha no `--prompt` nomes que aparecem de verdade. Com palavras comuns ("panela, fogão"), num trecho cantado, o Whisper escreveu "fogão, fogão, fogão…" por 12 s. Sem o prompt, o trecho saiu vazio e o resto saiu certo. Em música, a letra confiável é a legenda queimada (`textos.py legendas`).
- **Trecho só de música:** forçar a transcrição (`no_speech_threshold` alto) só gera palavras inventadas. Vazio quer dizer instrumental.
- **Cortes:** troca de pose ou de careta no mesmo cenário fica perto do limiar. No vídeo da panela, uma pegou em 40,0 s e a mesma não pegou na repetição, em 92,1 s. Não é corte de cena, então tanto faz. Corte de cena de verdade passa com folga (razão de 3 a 18).
- **Faixa do `nitidez.py`:** segue o detalhe, não a nitidez. Céu, estrada ou fundo chapado de desenho animado ficam de fora mesmo estando nítidos. Barra de verdade é só o que sai em `barras` / `area_util`; no desenho animado, a área útil foi o quadro inteiro.
- **Legenda animada** (que cresce ou entra palavra por palavra) vira várias legendas seguidas, e o recorte da folha pode sair cortado. Leia a sequência inteira.
- **Folha de trechos:** o rótulo cobre o canto de cima à esquerda, onde costuma ficar o logo. A marca fixa sai no `textos.py marcas`.

## O que precisa existir na sessão (a pasta temporária some)
- Programas: `ffmpeg`, Python com `numpy`, `Pillow`, `opencv-python-headless`, `faster-whisper`, `onnxruntime`, `piper-tts` e `yt-dlp`. Também a fonte Inter (pacote `fonts-inter`). Reinstalar o que já foi aprovado na montagem só pede um aviso de uma linha.
- Modelos (baixados de novo quando faltam):
  - a voz do Piper `pt_BR-faber-medium` (`.onnx` + `.onnx.json`), do Hugging Face;
  - o faster-whisper `small`, que baixa sozinho;
  - o LaMa em ONNX (~200 MB), com o caminho em `LAMA_ONNX`.
- O FLUX.2 Klein 4B (~16 GB: transformer 7,75 GB, Qwen3 8 GB, VAE 0,17 GB), baixado com `HF_HUB_DISABLE_XET=1` e `allow_patterns` só nas subpastas (o arquivo único `flux-2-klein-4b.safetensors` repete o transformer). Os pacotes extras vão numa pasta à parte (`pip install --no-deps --target`), sem mexer no ambiente do Chatterbox.
- A fonte Anton fica em `.edicao/fontes/`.

## Scripts que ainda faltam (escrever na primeira vez que a etapa rodar)
- Conferência de cenas: nenhuma cena atravessa um corte do original.
- Conferência final: resolução, duração, loudness, tamanho, quadros pretos ou congelados.
