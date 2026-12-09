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
| `som/fin.sh` | Leva a mixagem a −14 LUFS e pico de −1,2 dBTP (limitador, depois loudnorm em duas passadas) e junta o áudio ao vídeo sem reencodar a imagem. | /som |
| `limpeza/nitido.py` | Acha a faixa nítida de cada trecho do vídeo de exemplo (Laplaciano por linha). | /engenhariareversa, /cenas |
| `limpeza/bordas.py` | Mede as bordas das barras borradas e a nitidez quadro a quadro, e grava `bordas.json`. | /engenhariareversa |
| `limpeza/limpa_aj.py` + `temporal_aj.py` | Apagam a legenda queimada com o fundo real de quadros vizinhos (alinhados por homografia). Só o que nunca aparece limpo vai para inpainting. | /cenas |
| `limpeza/lama_clean.py` | Apaga com o LaMa (IA), sem borrão. O modelo fica em `LAMA_ONNX`. | /cenas |
| `limpeza/limpa_hulk.py` + `limpa_hulk2.py` | Limpeza fina: máscara justa só nas letras, com o LaMa em janelas de 512 px na resolução nativa. | /cenas |

## Como um vídeo novo usa isso
1. Crie a pasta do vídeo na pasta temporária (`<scratchpad>/<slug>/`). Copie `exemplo-corrida-yago/*` para ela e `voz/*` para `<scratchpad>/<slug>/voz/`. O `narra.py` roda de dentro de `voz/` e grava o `texto.txt` na pasta de cima, que é onde o `cena_*.py` procura. O caminho da voz do Piper vai em `PIPER_VOZ`.
2. Renomeie para `cena_<slug>.py`, `render_<slug>.py` e `capa_<slug>.py`, e troque o nome `cena_corrida.py` dentro de `render_*.py`, `prev.py` e `capa_*.py`.
3. No `cena_<slug>.py`, troque só o que é do vídeo: `EXP`, `KEY`, as âncoras `wt('…')`, `FD` e `BOX` (a gameplay), as cenas e os cards. Os `src.replace(...)` do começo são ajustes de texto que aquele vídeo fez no motor. Mantenha ou tire conforme o vídeo, e confira o `assert`.
4. Quando o vídeo for aprovado, guarde o `cena_<slug>.py` final em `.edicao/videos/<slug>/` (no repositório). É o que permite refazer o vídeo numa sessão nova.

## Armadilhas conhecidas
- **Âncoras:** `wt('palavra')` devolve `None` quando a palavra mudou no roteiro. Um `None` quebra o tempo de um card ou o filtro de som. Confira todas depois de cada narração nova.
- **Tempos das palavras:** saem do áudio, mas o texto da legenda sai sempre do roteiro (difflib). Palavra que a transcrição não pegou ganha tempo interpolado. Use `EXP` para palavras que a transcrição junta ou separa ("para" → "pra").
- **Duração:** `DUR` = voz + 3,2 s de final. A voz precisa de pelo menos ~58 s para o vídeo passar de 60 s.
- **4K:** `scale=2160:3840:flags=lanczos,cas=0.35`, H.264 CRF 18 com `-maxrate 11M`, para ficar abaixo de 100 MB (limite do GitHub).
- **Som:** a voz é estendida com silêncio (`apad`) até o fim antes do ducking, e há fade de 0,8 s no fim. Sem isso, a trilha some ou corta nos últimos segundos.
- **Pasta:** `prev.py`, `render_*.py` e `capa_*.py` dão `exec` no `cena_*.py` da pasta atual, então rode-os de dentro da pasta do vídeo.
- **fin.sh** grava `mix_lim.wav` e `mix_final.wav` na pasta atual.

## O que precisa existir na sessão (a pasta temporária some)
- Programas: `ffmpeg`, Python com `numpy`, `Pillow`, `opencv-python-headless`, `faster-whisper`, `onnxruntime`, `piper-tts` e `yt-dlp`. Também a fonte Inter (pacote `fonts-inter`). Reinstalar o que já foi aprovado na montagem só pede um aviso de uma linha.
- Modelos (baixados de novo quando faltam):
  - a voz do Piper `pt_BR-faber-medium` (`.onnx` + `.onnx.json`), do Hugging Face;
  - o faster-whisper `small`, que baixa sozinho;
  - o LaMa em ONNX (~200 MB), com o caminho em `LAMA_ONNX`.
- A fonte Anton fica em `.edicao/fontes/`.

## Scripts que ainda faltam (escrever na primeira vez que a etapa rodar)
- `reversa/`: cortes do original por diferença entre quadros, nitidez por quadro e folha de contato por trecho.
- Conferência de cenas: nenhuma cena atravessa um corte do original.
- Conferência final: resolução, duração, loudness, tamanho, quadros pretos ou congelados.
