---
name: cenas
description: "Prepara as cenas de cada frase: recorta a gameplay limpa do vídeo de exemplo (só a área nítida, sem a legenda antiga, sem piscar cena de outro corte), tira o texto que sobrar sem borrão, usa a gameplay da própria pessoa, ou anima as imagens aprovadas (vídeo por IA). Use em /cenas, depois da /narracao (ou das /imagens)."
---

# cenas

Esta etapa entrega um trecho de imagem limpo para cada momento da narração. Não monta o vídeo e não põe os cards.

- **Lê:**
  - o bloco `ficha`: os trechos do original, os cortes, a área nítida e os problemas de cada trecho;
  - o bloco `narracao`: as frases e os tempos;
  - o bloco `imagens`, no vídeo por IA;
  - o perfil: `estilo-motion.md`, seção Gameplay.
- **Escreve:**
  - o bloco `cenas` no estado: a lista `c01…`, com a frase, a origem (arquivo, início e fim no tempo do original), a caixa de recorte, a velocidade e a limpeza feita;
  - os quadros limpos e os clipes em `<scratchpad>/<slug>/cenas/`.
- **Próximo passo:** `/montar`.

Se a narração (e as imagens, quando o vídeo pede) não estiver `concluido`, pare e sugira terminar.

## Ofício
### Gameplay do vídeo de exemplo
- **Cada cena casa com a frase:** a gameplay mostra o que a voz está falando naquele momento. Escolha pela tabela da ficha ("t07: o carro na garagem").
- **Termina antes do próximo corte do original**, pela lista de cortes da ficha. Senão, aparece por 2 a 5 quadros uma cena que não tem a ver com a frase (no vídeo da garagem, o fim da cena do portão mostrava o carro branco com a etiqueta "Porsche rosa"). O script confere que nenhuma cena atravessa um corte.
- **Só a área nítida:** o card mostra a faixa nítida do trecho. A faixa borrada de cima e a área da legenda do criador ficam de fora. A borda é medida em cada trecho.
- **Limpeza sem borrão**, nesta ordem:
  1. Recortar o texto fora.
  2. Preencher com o fundo real de quadros vizinhos alinhados (`limpeza/temporal_aj.py`).
  3. Só no que sobrou dentro da área, usar IA (o LaMa, por `limpeza/lama_clean.py` ou `limpa_hulk2.py`), com máscara justa nas letras e em resolução nativa.

  Nunca desfocar e nunca deixar mancha. Se a IA deixa mancha (o que costuma acontecer sobre pessoas e sobre fundo claro), recorte fora ou troque de trecho.
- **Transições borradas do criador** ficam de fora: são os quadros de nitidez baixa marcados na ficha.
- **Velocidade:** acelere ou desacelere um pouco o trecho para caber na frase. Se precisar de mais que isso, troque o trecho ou divida a frase em dois.
- **Variedade:** não repita o mesmo trecho em seguida. Se precisar repetir, use outro pedaço dele.
- **Crédito:** a gameplay de outro criador entra na descrição (`🎮 gameplay: @…`).

### Gameplay da própria pessoa
Ela grava sem legenda, então é só escolher e recortar. Se faltar um trecho, peça o arquivo com o nome esperado.

### Vídeo animado por IA
- Cada quadro-chave aprovado vira um clipe (imagem para vídeo): pelo Higgsfield (Kling, com quadro inicial e, se precisar, quadro final) ou, de graça, pela skill `/ltx25-image-to-video` num ComfyUI.
- Mostre o custo total e espere o "sim". Gere um clipe de teste antes do lote.
- A duração de cada clipe sai do tempo da frase, com 0,5 s de folga para o corte. Um clipe que aparece várias vezes no vídeo (o do tribunal, no vídeo do hacker) é gerado uma vez só.
- Confira cada clipe: o personagem igual ao da ficha, as mãos, nada derretendo e nenhum texto inventado. A skill `/shot-qc` ajuda a achar quadro preto, congelado ou piscando.

## Scripts
| Script | O que faz | Armadilhas |
|---|---|---|
| `exemplo-corrida-yago/cena_corrida.py` (`FD`, `BOX`, `seq`) | recorta a caixa nítida e lista os quadros de cada trecho | quadro inicial fora do trecho; caixa medida em outro trecho |
| `limpeza/limpa_aj.py` + `temporal_aj.py` | apaga a legenda com o fundo real dos vizinhos | a máscara (`mask_of`) é feita para um estilo de legenda: ajustar a cor e a faixa |
| `limpeza/lama_clean.py`, `limpa_hulk2.py` | LaMa em janelas de 512 px, na resolução nativa | o modelo fica em `LAMA_ONNX`; só com máscara justa |
| conferência de cortes (escrever na 1ª vez) | garante que nenhuma cena atravessa um corte do original | usar o tempo do original, não o do vídeo novo |

## Passo a passo
1. Rode o status.
2. Monte o plano das cenas, uma linha por frase (`c01 · f1 "texto" → t03 2,1–4,8 · caixa · 1,1×`), e mostre como uma tabela curta.
3. Rode a conferência automática (cortes, nitidez, velocidade) e monte uma folha de contato com o primeiro e o último quadro de cada cena.
4. Faça a limpeza do que precisar.
5. Grave o bloco `cenas`.

## Resumo no chat
A tabela de cenas, o que foi limpo e como, o que ficou de fora e por quê, e a folha de contato. Marque `aguardando_aprovacao`.

## Revisão
Por número: "c05 troca por outra parte", "c08 mais rápido". Ajuste só as cenas citadas e anote os aprendizados.

## Aprovação
Marque `concluido`, diga quantos aprendizados ficaram anotados, faça commit e push e sugira `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca desfocar para esconder texto.
- Nunca mover, renomear ou apagar arquivos do projeto.
- Falar com a pessoa em português, de forma curta.
