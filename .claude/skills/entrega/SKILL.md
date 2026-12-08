---
name: entrega
description: "Fecha o vídeo: conferência final (4K, mais de 60 s, −14 LUFS, menos de 100 MB, nada piscando nem sobrando do criador), capa, descrições para TikTok, Reels e Shorts, comentário para fixar, respostas prontas, commit e envio dos arquivos. Use em /entrega, depois do /som."
---

# entrega

Esta etapa confere o vídeo final, cria a capa e os textos de postagem, registra o vídeo na montagem e manda tudo para a pessoa.

- **Lê:**
  - o vídeo final `<slug>_4k.mp4`;
  - os blocos `roteiro` (os fatos e as fontes), `cenas` (os créditos) e `cards`;
  - o perfil (`estilo-entrega.md`);
  - as descrições anteriores em `marca/descricao_*.md`, para não repetir o mesmo texto.
- **Escreve:**
  - `capa_<slug>.png` na raiz e `marca/descricao_<slug>.md`;
  - uma linha nova em "Vídeos já feitos" no `.edicao/montagem.md`;
  - o bloco `entrega` no estado.

Se o `/som` não estiver `concluido`, pare e sugira terminá-lo.

## 1. Conferência final (por script, que recusa o que não bater)
- 2160×3840, 30 fps, H.264 + AAC 48 kHz, com `+faststart`.
- Duração acima de 60 s.
- −14 LUFS (±0,5) e pico de no máximo −1 dBTP.
- Menos de 100 MB (o limite do GitHub).
- Nenhum quadro preto, congelado ou piscando fora do lugar (a skill `/shot-qc` ajuda).
- Uma folha de contato do vídeo inteiro (um quadro a cada ~1,25 s), olhada pelo Claude para achar legenda antiga, @ de outro criador, mancha ou texto cortado.

Na primeira vez, escreva o script de conferência em `.edicao/scripts/` e anote no README.

## 2. Capa (1080×1920)
- Segue a fórmula da capa de curiosidade do perfil: 2 a 4 palavras gigantes, seta e círculo no detalhe, sobre o quadro mais claro e nítido da gameplay.
- Tudo o que importa precisa caber nos cortes do feed: 4:5 do Instagram e 3:4 do TikTok. Gere a folha com os dois cortes e confira.
- Base: `.edicao/scripts/exemplo-corrida-yago/capa_cor.py`.

## 3. Descrição (`marca/descricao_<slug>.md`)
No formato das anteriores (modelo: `marca/descricao_corridas_yago.md`):
- TikTok;
- Instagram Reels;
- YouTube Shorts;
- comentário para fixar;
- respostas prontas;
- "Antes de postar": o arquivo, a capa, de onde vêm os fatos, a voz usada, o crédito da gameplay e o horário;
- "Por que funciona".

Os fatos seguem o roteiro: o que só uma fonte diz não vira certeza nas respostas prontas.

## 4. Fechar
1. Acrescente uma linha em "Vídeos já feitos" no `.edicao/montagem.md`, com o que o vídeo trouxe de novo.
2. Faça commit e push: vídeo, capa, descrição, roteiro, estado, o `cena_<slug>.py` e os scripts novos.
3. Mande para a pessoa o vídeo, a capa e a descrição.
4. Diga quantos aprendizados estão anotados e ofereça o `/editar aprendizados`.
5. Marque a etapa `concluido`.

## Revisão
Se a pessoa pedir um ajuste no vídeo depois da entrega, volte à etapa certa (texto: `/roteiro`; imagem: `/montar`; som: `/som`). Gere a versão nova com `_v02` e nunca sobrescreva a entregue.

## Regras comuns
Antes de começar, leia `.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca mover, renomear ou apagar arquivos do projeto.
- Falar com a pessoa em português, de forma curta.
