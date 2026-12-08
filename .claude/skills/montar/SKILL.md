---
name: montar
description: "Monta o vídeo no estilo cidade neon: primeiro o mapa dos cards (o que aparece em cada frase, aprovado no chat), depois o render em 1080 para revisar e, aprovado, o render ampliado para 4K. Use em /montar, depois das /cenas."
---

# montar

É a etapa que mais decide a cara do vídeo. Primeiro ela planeja (o mapa dos cards, aprovado no chat) e depois renderiza. A trilha e os efeitos sonoros ficam para o `/som`.

- **Lê:**
  - os blocos `narracao` (as frases e as palavras com tempo), `cenas` e `imagens`;
  - o perfil: `identidade.md`, `estilo-motion.md` e `catalogo.md`;
  - o motor `.edicao/scripts/motor/cidade_neon.py` e o vídeo mais recente como exemplo (`.edicao/scripts/exemplo-corrida-yago/`).
- **Escreve:**
  - `.edicao/videos/<slug>/mapa.md` e, depois da aprovação, `.edicao/videos/<slug>/cena_<slug>.py` (o roteiro visual);
  - o bloco `cards` no estado: id, tempo, tipo, palavra-gatilho, status e os eventos para o som;
  - os renders em `<scratchpad>/<slug>/`.
- **Próximo passo:** `/som`.

Se as cenas não estiverem `concluido`, pare e sugira terminá-las.

## Ofício
### 1. O mapa dos cards (planejar o vídeo inteiro, sem renderizar)
- **O conteúdo decide o card.** Para cada frase, use a forma visual que explica melhor aquela ideia: a gameplay no outdoor da torre, um card de passo, um número grande, uma comparação, o mapa-planeta com a rota, o leque de cenas, o celular com a mensagem, o teclado, o checklist…
- **O catálogo é repertório, nunca obrigação.** Cada vídeo ganha pelo menos um card novo, nascido do assunto (o cofre do bunker, a ampulheta da corrida).
- **O gancho primeiro, e com mais detalhe:** o título gigante neon no primeiro segundo e a promessa visível antes de 1,5 s.
- **Uma coisa protagonista por vez.** A gameplay manda; o card de passo, a etiqueta e a legenda não brigam com ela.
- **Palavra-gatilho:** cada entrada importante tem uma palavra e o tempo exato dela. O elemento entra **na palavra**, não num intervalo fixo.
- **Tempo de leitura:** card com texto fica na tela até ~1 a 1,5 s depois da última palavra, salvo se uma troca obrigar a sair antes.
- **Trocas de passo:** a câmera da cidade mergulha com os rastros. Varie as trocas ao longo do vídeo.
- **Eventos para o som:** cada entrada, troca, revelação e valor em dinheiro vira um evento (tempo, tipo e força) no bloco `cards`.
- **Como mostrar o mapa:** numerado, por exemplo `k01 · 0,0–1,4 · título "ESSA CORRIDA SOME" · gatilho "some" (1,02 s)`. O gancho vai frase por frase; o corpo pode ir por bloco.

### 2. O render
- **Base:** copie o roteiro visual do vídeo mais recente e troque só o que é do vídeo: o texto, as âncoras (`wt('palavra')`), as palavras-chave da legenda (`KEY`), as cenas e os cards.
  - O motor não muda.
  - Card novo é escrito no script do vídeo. Se ficar bom, pode virar peça do motor numa mudança aprovada, com teste de regressão.
- **Prévia antes do render:** uma folha de contato em tempos-chave (`prev.py`). Confira se a legenda não cobre a gameplay, se nenhum texto sai da tela, se o card está centralizado e se a palavra-chave está certa.
- **Primeira vez de todas** (o teste do fluxo): renderize primeiro só o gancho (~8 s) para a pessoa conferir, e depois o resto.
- **Render 1080, para revisar:** em 4 partes paralelas, em segundo plano, junto com a voz.
- **Depois de aprovado, render 4K:** `scale=2160:3840:flags=lanczos,cas=0.35`, H.264 com CRF 18 e teto de 11 Mb/s.
- **Conferir o arquivo:**
  - a duração é a da voz mais o final;
  - 30 fps e a resolução certa;
  - nenhum quadro preto ou congelado fora do lugar (`/shot-qc` ajuda);
  - a última palavra da legenda aparece;
  - o CTA final tem tempo de leitura.

### 3. Vídeo animado por IA (sem a cidade)
Os clipes das cenas entram em tela cheia, com a legenda do perfil por cima e só os cards de motion que o roteiro pede (um contador, o CTA). O render é o mesmo, em 1080 e depois em 4K.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `motor/cidade_neon.py` | a cidade, a torre, a legenda, os cards, o planeta e o mascote | não reformatar: os vídeos fazem `src.replace` no texto dele |
| `exemplo-corrida-yago/cena_corrida.py` | o roteiro visual de um vídeo inteiro | `wt()` devolve `None` se a palavra mudou: conferir todas as âncoras |
| `exemplo-corrida-yago/prev.py` | a folha de contato em tempos escolhidos | rodar na pasta do vídeo |
| `exemplo-corrida-yago/render_cor.py` | o render em 4 partes, a mixagem e o 4K (`K4=1`) | faz vídeo e som juntos; na primeira vez, separar a parte do som para o `/som` |

## Passo a passo
1. Rode o status.
2. Monte o mapa dos cards no chat e espere a aprovação por número.
3. Escreva o script do vídeo, gere a prévia e confira.
4. Renderize em 1080 (em segundo plano) e mande o vídeo para a pessoa.
5. Na revisão, renderize de novo com versão nova (`_v02`).
6. Depois de aprovado, renderize em 4K (vídeo e voz) e guarde o script do vídeo no repositório.

## Resumo no chat
O que entrou de novo, o que precisa de atenção e o vídeo em 1080. Marque `aguardando_aprovacao`.

## Revisão
- Por número (`k07 mais tempo`) ou por tempo (`em 0:23 a legenda cobre o carro`). Junte vários pedidos antes de renderizar de novo.
- Feedback geral ("tá básico", "sem vida"): refaça os cards citados com outra ideia, em vez de retocar.
- Card que deu certo e pode voltar em outros vídeos: proponha entrar no catálogo do perfil (anote no caderno).

## Aprovação
Marque `concluido`, diga quantos aprendizados ficaram anotados, faça commit e push e sugira `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- O motor só muda com pedido da pessoa e teste de regressão.
- Nunca mover, renomear ou apagar arquivos do projeto.
- Falar com a pessoa em português, de forma curta.
