---
name: som
description: "Faz o som do vídeo: trilha própria, efeitos (whoosh nas trocas, riser antes do clímax, impacto na revelação, moedas no dinheiro), ducking da trilha sob a voz e a mixagem final em −14 LUFS, juntada ao vídeo 4K. Use em /som, depois do /montar."
---

# som

O som entra por último, sobre o vídeo já aprovado. Esta etapa decide onde entra som e qual, monta a trilha e entrega o vídeo final com a mixagem em −14 LUFS.

- **Lê:** o bloco `cards` (os eventos para o som), o bloco `cenas` (as trocas de cena no vídeo novo), o bloco `narracao` e o perfil (`estilo-som.md`).
- **Escreve:**
  - o bloco `som` no estado: a lista `s01…`, com o tempo, o tipo, a camada e o nível;
  - `<scratchpad>/<slug>/mix_final.wav`;
  - o vídeo final `<slug>_4k.mp4` na raiz do repositório (o vídeo 4K do `/montar` com a mixagem final).
- **Próximo passo:** `/entrega`.

Se o `/montar` não estiver `concluido`, pare e sugira terminá-lo.

## Ofício
1. **O som segue o que se vê.** Evento visível pede som; o que não aparece, não. Troca de passo, entrada de card grande, revelação e dinheiro pedem som. Mudança mínima de quadro, não.
2. **Um protagonista por momento:** no máximo 3 camadas (principal, grave e apoio), cada uma numa faixa de frequência.
3. **Antecipação e resolução:** o riser (~2 s) termina seco no evento, e nada toca nos ~0,5 s antes do impacto. O maior impacto vai na revelação principal; antes dela, só sons menores.
4. **Sincronia:** impacto e pop começam no evento. O **pico** do whoosh cai no quadro da troca, por isso ele começa ~0,18 s antes.
5. **Variação:** o mesmo som exato não se repete em menos de ~20 s. Varie a altura e a duração.
6. **Trilha própria,** sintetizada no script (sem direitos de terceiros), no ritmo do perfil:
   - ducking pela voz (sidechain);
   - fade de 0,8 s no fim;
   - a voz estendida com silêncio até o fim do vídeo **antes** do ducking, para a trilha não sumir nem cortar nos últimos segundos.
7. **Nível:** os efeitos ficam abaixo da voz, e nada fica mais alto que ela, salvo o impacto da revelação. O final fica em −14 LUFS integrado, com pico de −1,2 dBTP (`som/fin.sh`: limitador antes, depois `loudnorm` em duas passadas, linear).
8. **Som de fora** (biblioteca, pacote) só com licença clara ou mandado pela pessoa. O padrão é sintetizar.

## Perfil
`estilo-som.md`: a receita da trilha, dos efeitos e dos níveis.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `exemplo-corrida-yago/render_cor.py` (a parte do som) | a trilha de 120 BPM, o whoosh nos cortes, o riser, o impacto, as moedas, o ducking e a mixagem | os tempos vêm das âncoras do script do vídeo, e um `None` quebra o filtro |
| `som/fin.sh` | leva a −14 LUFS e −1,2 dBTP e junta o áudio ao vídeo sem reencodar a imagem | grava `mix_lim.wav` e `mix_final.wav` na pasta atual |

Na primeira vez, separe a parte do som do `render_*.py` num script próprio (`.edicao/scripts/som/`). Confira que ele dá a mesma mixagem do vídeo da corrida do Yago, para garantir que nada mudou.

## Passo a passo
1. Rode o status.
2. Junte a lista de eventos (do bloco `cards` e das trocas de cena) e escreva o rascunho dos sons (`s01 · 12,40 · whoosh · troca de passo · principal`).
3. Gere a trilha e os efeitos e mixe sobre o vídeo em 1080, para a pessoa ouvir (é rápido).
4. Depois de aprovado, faça a mixagem final sobre o vídeo 4K e rode o `fin.sh`, gerando `<slug>_4k.mp4`.
5. Meça: −14 LUFS (±0,5), pico de no máximo −1 dBTP, e o som não corta no fim.

## Resumo no chat
Quantos sons entraram, os momentos fortes e a medição final. Marque `aguardando_aprovacao`.

## Revisão
- `s12 mais baixo`: 3 dB a menos.
- `s05 tira`.
- `troca o s07`: outro som com o mesmo papel.
- `s03 um quadro antes`.
- "trilha mais baixa".

Se a pessoa aprovar um nível diferente do perfil, anote no caderno: é aprendizado para o perfil.

## Aprovação
Marque `concluido`, diga quantos aprendizados ficaram anotados, faça commit e push e sugira `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca mover, renomear ou apagar arquivos do projeto.
- Falar com a pessoa em português, de forma curta.
