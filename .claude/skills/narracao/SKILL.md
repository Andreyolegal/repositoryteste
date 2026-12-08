---
name: narracao
description: "Gera a narração do roteiro aprovado (ElevenLabs ou a voz grátis Piper), testa a pronúncia antes e tira o tempo de cada palavra, alinhado ao texto do roteiro, para a legenda e os cards. Use em /narracao, depois do /roteiro."
---

# narracao

Esta etapa entrega a voz pronta e o tempo de cada palavra. Não mexe no texto: se uma frase precisar mudar, isso volta para o `/roteiro`.

- **Lê:** o bloco `roteiro` (os pares legenda/falado e as pausas), o `.edicao/roteiros/<slug>-texto-voz.txt` e o perfil (`estilo-som.md`, seção Voz).
- **Escreve:**
  - em `<scratchpad>/<slug>/voz/`: `narracao.wav` (48 kHz), `narr.json` (o tempo por palavra) e `segmentos.json`;
  - no repositório, cópias em `.edicao/roteiros/<slug>-narracao.flac` e `<slug>-tempos.json`;
  - o bloco `narracao` no estado: a voz usada, a duração e o início e o fim de cada frase.
- **Próximo passo:** `/imagens`, se o vídeo pede imagens; senão, `/cenas`.

Se o roteiro não estiver `concluido`, pare e sugira terminá-lo.

## Ofício
- **Qual voz:**
  - **ElevenLabs,** quando há créditos: conferir o saldo antes; a voz e o modelo são os do perfil; o custo precisa ser aprovado. A pessoa também pode gerar no site e mandar o MP3.
  - **Piper** (grátis), quando não há créditos: `.edicao/scripts/voz/narra.py`, com a voz em `PIPER_VOZ`.
- **Teste de pronúncia primeiro:** gere só as frases com nome próprio, número e palavra em inglês, e confira pela transcrição (o que o Whisper entende é o que o público entende). Ajuste a escrita falada e só então gere tudo.
- **Montagem da voz (Piper):** frase por frase, com 0,12 s entre as frases e as pausas do roteiro. Filtro: passa-alta em 80 Hz, +2 dB em 3 kHz, compressor leve e `loudnorm` em −14. Saída em 48 kHz.
- **Tempo por palavra:** `voz/tw_v.py` (faster-whisper `small`, int8, CPU), com `word_timestamps` e um `initial_prompt` com os nomes próprios do roteiro, sobre o áudio em float32 16 kHz mono.
- **Alinhar ao texto do roteiro** (difflib, como no `exemplo-corrida-yago/cena_corrida.py`): a legenda usa sempre a grafia do roteiro, e a palavra que a transcrição não pegou ganha um tempo interpolado.
- **Palavra mal entendida é sinal de pronúncia ruim** (no vídeo do hacker, "um dia antes" foi entendido como "com diantes"). Troque a escrita falada e gere de novo só aquela frase.
- **Duração:** a voz mais ~3 s de final precisa passar de 60 s.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `voz/narra.py` | gera com o Piper as frases, as pausas e o filtro, e grava `narracao.wav`, `segmentos.json` e `../texto.txt` | rodar dentro de `<scratchpad>/<slug>/voz/`; a voz do Piper fica em `PIPER_VOZ` |
| `voz/tw_v.py` | a transcrição com o tempo por palavra | trocar o `initial_prompt` pelos nomes deste vídeo; a entrada é `.raw` float32 16 kHz |

## Passo a passo
1. Rode o status.
2. Veja se há créditos na ElevenLabs. Com créditos e a voz aprovada, gere com o custo aprovado. Sem créditos, use o Piper (instale se faltar, avisando).
3. Faça o teste de pronúncia das frases difíceis, ajuste e gere a narração inteira.
4. Transcreva, alinhe e confira a duração e as palavras trocadas.
5. Grave os arquivos e o bloco `narracao`.
6. Mande o MP3 para a pessoa ouvir.

## Resumo no chat
A voz usada, a duração, as frases com pronúncia ajustada e o MP3. Marque `aguardando_aprovacao`.

## Revisão
- "f5 mais devagar", "fala X assim": gere de novo só as frases citadas quando der (Piper) e recalcule os tempos.
- Correção de pronúncia vale para outros vídeos: anote no caderno.

## Aprovação
Marque `concluido`, diga quantos aprendizados ficaram anotados, faça commit e push e sugira `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca mover, renomear ou apagar arquivos do projeto.
- Falar com a pessoa em português, de forma curta.
