# Regras comuns das skills de edição

Todas as skills de edição (`/editar` e as etapas) leem este arquivo uma vez por sessão. Mudou uma regra geral? Mude aqui, não em cada skill.

## Onde fica cada coisa (caminhos a partir da raiz do repositório)
| O quê | Onde |
|---|---|
| Ferramentas e scripts já testados | `.edicao/scripts/` (o índice está em `.edicao/scripts/README.md`) |
| Perfil (o gosto da pessoa) | `.edicao/perfis/<perfil>/`. Hoje só existe o `cidade-neon` |
| Estado de cada vídeo | `.edicao/videos/<slug>/projeto.json`, mais os arquivos pequenos das etapas |
| Roteiro | `.edicao/roteiros/<slug>.md` e `<slug>-texto-voz.txt` |
| Caderno de aprendizados | `.edicao/aprendizados.md` (um só, para todos os vídeos) |
| Arquivos pesados (quadros, partes do render, áudio de trabalho) | pasta temporária da sessão (scratchpad), em `<scratchpad>/<slug>/` |
| Entregas | raiz do repositório: `<slug>_4k.mp4` e `capa_<slug>.png`. A descrição vai em `marca/descricao_<slug>.md` |
| Decisões da montagem e vídeos já feitos | `.edicao/montagem.md` |

`<slug>` é o nome curto do vídeo, em minúsculas e com `_` (ex.: `corridas_yago`). É o mesmo em todos os arquivos.

## 1. Conversa e segurança
- Falar com a pessoa em português, em frases curtas, sem jargão sem explicar.
- Nunca mover, renomear ou apagar vídeos, capas, roteiros ou arquivos de marca da pessoa. Na pasta temporária, apagar só arquivo por arquivo, nunca com curinga.
- Nunca sobrescrever uma entrega: sempre versão nova (`_v02`, `_v03`).
- **Créditos** (Higgsfield, ElevenLabs ou outro serviço pago): mostrar o custo e esperar o "sim" antes de gerar. Fazer um teste antes de qualquer lote.
- **Pessoas reais:** nenhuma imagem ou vídeo de IA de pessoa real (criador, celebridade, o próprio personagem da notícia). Boato é contado como boato.
- Chave de API ou senha nunca passa pelo chat.

## 2. A sessão na nuvem
- A pasta temporária some quando a sessão acaba. O que precisa sobreviver vai para o repositório, com commit e push no branch da sessão: estado, roteiros, scripts novos e entregas.
- Arquivo acima de 100 MB não sobe para o GitHub. Por isso o vídeo final tem teto de 11 Mb/s.
- **Programas:** no começo de cada sessão, conferir só o que a etapa vai usar (ex.: `piper`, `faster_whisper`, `cv2`, `onnxruntime`, `yt-dlp`, a fonte Inter). Reinstalar o que já foi aprovado (lista em `.edicao/montagem.md`, seção Ambiente) só pede um aviso de uma linha. Programa novo: explicar o que é e esperar o "sim".
- **Arquivos de trabalho que sumiram** (sessão nova): refazer pelos scripts a partir do que está no repositório. Não pedir de novo à pessoa o que ela já aprovou.

## 3. Estado do vídeo sem ler o arquivo inteiro
Ler e mudar o estado sempre pelo script de estado, `python3 .edicao/scripts/estado.py`:
- `lista`: os vídeos e a etapa em que cada um está;
- `novo <slug>`: cria a pasta e o `projeto.json`;
- `<slug> status`: onde o vídeo está, com as pendências e os alertas;
- `<slug> <bloco>`: o resumo de um bloco (`--json` mostra o bloco inteiro);
- `<slug> --set <caminho> <valor>` e `<slug> --etapa <etapa>=<status>`;
- `<slug> --pendencia <etapa> "<texto>"` anota uma pendência, e `<slug> --resolver <id>` resolve.

Os status são `pendente`, `em_andamento`, `aguardando_aprovacao`, `concluido` e `nao_precisa`. Os blocos inteiros (`ficha`, `roteiro`, `narracao`, `imagens`, `cenas`, `cards`, `som`, `entrega`) são gravados pelos scripts de cada etapa, com a data em `atualizado`. Se o script de estado ainda não existir, a skill `/editar` o escreve primeiro.

## 4. O Claude decide, os scripts calculam
- O Claude decide pelo texto: o que entra, onde entra e qual som usar. Tempo de palavra, quadros, bordas e níveis ficam com os scripts.
- Antes de escrever um script, olhar `.edicao/scripts/README.md`: quase tudo já existe, feito em vídeos anteriores. Copiar para a pasta do vídeo e adaptar a cópia. O motor e os scripts guardados só mudam com pedido da pessoa.
- Script novo que funcionou num vídeo vai para `.edicao/scripts/` e entra no README, com o que faz, como se usa e as armadilhas.
- Mexeu num script que já funcionava? Comparar com o resultado de antes (os mesmos quadros e o mesmo áudio) antes de usar. Mudança que ninguém pediu é bug.

## 5. Caderno de aprendizados (`.edicao/aprendizados.md`)
Anotar na hora, durante a revisão de qualquer etapa, toda correção, elogio ou preferência que vale para outros vídeos:
- "legenda menor", "esse whoosh ficou ótimo": **anota**;
- "tira essa frase": **não anota**, porque é só deste vídeo;
- na dúvida, anota com "(talvez só deste vídeo)".

O formato é `- [ ] <etapa> · <slug> · <o que foi pedido, com contexto> · <dd/mm>`. Quando for aplicado, vira `- [x] … → <onde entrou>`; se era só daquele vídeo, `- [-] …`. Nunca apagar linhas. Anotar não é mudar: as skills e o perfil só mudam quando a pessoa pedir (seção 7).

## 6. Ponto salvo, pendência e fechar uma etapa
- **Ponto salvo** é quando a etapa terminou, as revisões foram aplicadas, os arquivos foram gravados e o commit e o push foram feitos. Só aí sugerir `/clear` e `/editar`.
- **Pendência:** um pedido ainda não aplicado é anotado na hora (`--pendencia`) e aparece no status.
- **Fechar a etapa:** marcar `concluido`, dizer quantos aprendizados ficaram anotados, fazer commit e push e sugerir `/clear` e `/editar`.
- Uma etapa por vez. Nunca encadear a próxima sozinho.
- Algo aprovado mudou depois (o roteiro mudou depois da narração, por exemplo)? Avisar quais etapas precisam ser refeitas antes de seguir.

## 7. Aplicar os aprendizados (quando a pessoa pedir)
1. Ler as linhas `- [ ]` do caderno.
2. Propor onde cada uma entra: gosto vai para o perfil; ofício (vale para qualquer vídeo) vai para a skill da etapa; o que vale para todas as etapas vai para este arquivo.
3. A pessoa filtra. Gravar só o que ela aprovou, mostrando antes o texto das mudanças maiores. Marcar cada linha e fazer commit.

## 8. Formato fixo de entrega
- Vertical 9:16, 30 fps, com **mais de 60 s**.
- Render em 1080×1920, entregue em **4K (2160×3840)**.
- **−14 LUFS**, com pico de −1,2 dBTP.
- Sem marca d'água.
- Legendas e marcas antigas removidas sem borrão nem mancha.
- Cada vídeo sai com capa, descrições para TikTok, Reels e Shorts, comentário para fixar e respostas prontas.
