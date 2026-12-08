---
name: engenhariareversa
description: "Destrincha o vídeo de exemplo de outro criador (link do TikTok, Instagram, X ou arquivo). Baixa, transcreve, acha os cortes do original, a área nítida de cada trecho e as legendas e marcas queimadas, e entrega a ficha: a estrutura (gancho, passos, recompensa, final), o que a gameplay mostra em cada momento e os fatos para conferir. Sem vídeo de exemplo, faz a pesquisa do tema. Use em /engenhariareversa, logo depois de o /editar começar um vídeo."
---

# engenhariareversa

Esta etapa entende por que o vídeo de exemplo funciona e o que dá para aproveitar dele, sem copiar. Ela entrega a ficha para o roteiro e o mapa técnico da gameplay para as cenas. Não escreve o roteiro e não corta nada.

- **Lê:** a `origem` no estado e o perfil (`estilo-roteiro.md`).
- **Escreve:** `.edicao/videos/<slug>/ficha.md`, o bloco `ficha` no estado (trechos, cortes, área nítida e problemas de cada trecho) e os arquivos pesados em `<scratchpad>/<slug>/exemplo/`.
- **Próximo passo:** `/roteiro`.

Se o projeto não existir, pare e sugira o `/editar`.

## Ofício
### O que os scripts medem
1. **Baixar** com `yt-dlp`. Da nuvem, TikTok e X funcionam; o YouTube dá erro 403, então peça o arquivo à pessoa. Fazer o inventário com ffprobe: duração, fps, resolução e se tem áudio. Taxa de quadros variável (VFR): avisar e extrair os quadros a 30 fps fixos.
2. **Quadros:** extrair todos em JPG para a pasta temporária. É deles que as cenas tiram a gameplay.
3. **Transcrever** a fala do criador com o `.edicao/scripts/voz/tw_v.py` como base (áudio em float32, 16 kHz, mono). Vídeo em inglês: transcrever em inglês e traduzir na ficha.
4. **Cortes do original:** pela diferença entre quadros vizinhos, com o limiar conferido a olho numa folha de contato. Anotar cada corte em segundos e em número de quadro. É por essa lista que as cenas terminam antes do próximo corte: um trecho que passa do corte pisca por alguns quadros uma cena que não tem a ver com a narração.
5. **Transições borradas do criador:** medir a nitidez de cada quadro (variância do Laplaciano). Os quadros muito abaixo da mediana do trecho ficam marcados como "não usar".
6. **Área nítida de cada trecho:** a faixa sem as barras borradas e sem a legenda do criador. Usar `limpeza/nitido.py` e `limpeza/bordas.py` como base. Medir em cada trecho, porque o enquadramento muda.
7. **Textos queimados:** onde ficam a legenda, o @ do criador, a marca do TikTok ou do Instagram, setas, títulos ("LOCALIZAÇÃO", "SENHA") e o rosto do criador (tela dividida). Para cada trecho, dizer se está limpo, se dá para cortar o texto fora ou se só sai com IA.
8. **Folha de contato:** um quadro do meio de cada trecho, numerado e com o tempo. É ela que o Claude olha, em vez de abrir quadros soltos.

### O que o Claude entende
- **A estrutura**, com os tempos: o gancho (o que promete nos primeiros 1 a 3 s), o contexto, os passos ou itens, a recompensa ou revelação e o final (CTA). Quantos segundos tem cada parte.
- **Por que prende:** a promessa, a curiosidade aberta, o medo de perder, o número, a série.
- **O que a gameplay mostra em cada momento.** Isso vai virar card e cena.
- **Os fatos ditos** (nomes, valores, lugares, missões, datas): cada um vira uma linha "a conferir". O criador pode ter errado ou inventado. Boato fica marcado como boato.
- **O que não aproveitar:** imagem de IA de pessoa real, trecho com o rosto do criador, trecho com marca forte dele.

### Sem vídeo de exemplo
Quando o vídeo nasce de uma pesquisa (como o do portal do Vice City), a ficha sai da pesquisa:
- as fontes: guias, posts de quem descobriu o segredo, clipes de streamers no X;
- de onde a imagem pode vir: um clipe de streamer no X, a gameplay da pessoa ou cenas de IA;
- os fatos, cada um com a fonte.

Gameplay de outro criador sempre ganha crédito na descrição.

## Perfil
`estilo-roteiro.md`: a estrutura que funciona nos vídeos da pessoa, para comparar com a do exemplo.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `limpeza/nitido.py` | a faixa nítida de um trecho | o enquadramento muda entre trechos: medir por trecho, com margem de 6 px |
| `limpeza/bordas.py` | as bordas e a nitidez quadro a quadro | quadros escuros enganam a medida |
| cortes (escrever na 1ª vez) | a lista de cortes do original | um limiar fixo erra em cena escura e em flash: conferir na folha |
| folha de contato (escrever na 1ª vez) | um quadro por trecho, numerado | usar o quadro do meio do trecho, não o da borda |

Na primeira vez, guarde os scripts novos em `.edicao/scripts/reversa/` e anote no README.

## Passo a passo
1. Rode o status (`estado.py <slug> status`). Se a etapa já está concluída, mostre a ficha e pergunte se é para refazer.
2. Baixe o vídeo e rode o inventário, a extração de quadros, a transcrição, os cortes e a nitidez (em segundo plano se demorar).
3. Monte a folha de contato e leia a transcrição frase por frase.
4. Escreva o `ficha.md` com:
   - a origem: link, @ do criador, duração, idioma;
   - a estrutura com os tempos, e por que prende;
   - uma tabela de trechos, uma linha por trecho: `t01 · 0,00–3,60 · o que mostra · área nítida (y0–y1) · problemas · usar: sim / recortar / não`;
   - os fatos a conferir;
   - as ideias para o nosso vídeo (o que manter e o que melhorar) e o que não usar.
5. Grave o bloco `ficha` no estado, com os tempos em segundos do original.

## Resumo no chat
Curto: a duração, a estrutura (uma linha por parte), quantos trechos dá para usar limpos, os fatos que mais precisam de conferência e o caminho da ficha. Marque a etapa como `aguardando_aprovacao`.

## Revisão
A pessoa corrige a leitura ("o gancho é outro", "esse trecho não serve"). Ajuste a ficha e anote os aprendizados no caderno.

## Aprovação
Marque `concluido`, diga quantos aprendizados ficaram anotados, faça commit e push e sugira `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca copiar o texto do criador. A ficha descreve a estrutura; o roteiro escreve um texto novo.
- Nunca mover, renomear ou apagar arquivos do projeto.
- Falar com a pessoa em português, de forma curta.
