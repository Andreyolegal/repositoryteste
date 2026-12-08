---
name: imagens
description: "Gera as imagens de IA que o vídeo precisa: quadros-chave de vídeo animado, ficha de personagem, fundo de capa ou ilustração de card. Usa a skill /flux3-klein-stills (grátis, mas precisa de um ComfyUI com placa de vídeo, como o Google Colab) ou o Higgsfield (pago), sempre com o custo aprovado antes. Use em /imagens, depois da /narracao, só em vídeos que pedem imagem gerada."
---

# imagens

Esta etapa só roda quando o vídeo pede imagem gerada: vídeo animado por IA, capa com arte própria ou card com ilustração. Em vídeo de gameplay, os cards são desenhados no código, então a etapa fica `nao_precisa`.

- **Lê:** o bloco `roteiro` e o plano de cenas do `.md` do roteiro (se houver), o bloco `narracao` (a duração de cada frase) e o perfil (`identidade.md`).
- **Escreve:**
  - as imagens em `<scratchpad>/<slug>/imagens/`;
  - as aprovadas guardadas em `.edicao/videos/<slug>/imagens/` (JPG de qualidade alta quando o PNG passar de ~3 MB);
  - o bloco `imagens` no estado: id, para qual frase ou cena, prompt, semente, modelo, custo e status.
- **Próximo passo:** `/cenas`.

Se a narração não estiver `concluido`, pare e sugira terminá-la.

## Ofício
- **Ficha antes do lote:** num vídeo com personagem, comece pela ficha do personagem (frente, perfil e expressões). Depois de aprovada, ela é a referência de todas as cenas, para o personagem não mudar de rosto. Com vários personagens, a skill `/story-bible` ajuda a travar a descrição de cada um.
- **Prompt:** em inglês, com o bloco de estilo fixo (igual em todas as imagens), a descrição do personagem (sempre o mesmo texto) e só o que muda de cena para cena. Formato 9:16.
- **Pessoas reais, nunca:** nem rosto, nem nome, nem "parecido com". Criador, celebridade ou o personagem da notícia viram um personagem inventado.
- **Texto não vai na imagem**, porque a IA erra as letras. O texto entra pelo card, no código.
- **Uma imagem de teste antes do lote.** Conferir mãos, rosto do personagem, texto e o formato 9:16.
- **As duas rotas:**

  | Rota | Custo | Quando |
  |---|---|---|
  | `/flux3-klein-stills` (FLUX Klein no ComfyUI) | Grátis, mas precisa de um servidor ComfyUI com placa de vídeo. O Google Colab grátis só dá o nível mais simples ("draft"); ver `/google-colab-runner`. | Quando há tempo e o servidor está de pé. |
  | Higgsfield (conector) | Créditos. Conferir o saldo e o preço (`estimate_image_cost`) antes. | Quando precisa de qualidade e rapidez. |

- **Primeira vez pelo ComfyUI:** conferir o servidor com `/comfyui-preflight` antes de enviar o fluxo, e mostrar a primeira imagem antes do lote. O fluxo enxuto (FLUX.2 Klein 4B) é o mais leve.
- **Licença:** o vídeo é monetizado (Creator Rewards). Antes de usar uma imagem no vídeo, confira a licença do modelo: o FLUX.2 Klein 9B é tido como não comercial, e a do FLUX 3 Klein ainda não foi conferida. Avise a pessoa.
- **Custo:** mostrar o custo total do lote (ex.: 12 imagens × 2 créditos) e esperar o "sim".

## Perfil
`identidade.md`: o estilo das imagens e o que nunca usar.

## Passo a passo
1. Rode o status. Se o vídeo não precisa de imagens, marque `nao_precisa` e siga para o `/cenas`.
2. Faça a lista de imagens (`i01`, `i02`…), com o que cada uma mostra e para qual frase ou cena.
3. Escolha a rota, mostre o custo e espere o "sim".
4. Gere a ficha do personagem, se houver, e espere a aprovação.
5. Gere uma imagem de teste, espere a aprovação e só então gere o lote.
6. Monte uma folha de contato numerada com todas as imagens e peça a aprovação por número ("i04 refaz com…").
7. Guarde as aprovadas e grave o bloco `imagens`.

## Resumo no chat
A folha de contato, o custo gasto e o que falta. Marque `aguardando_aprovacao`.

## Revisão
Por número. Refaça só as imagens citadas: com a mesma semente e um ajuste no prompt quando a mudança é pequena, ou com uma semente nova quando muda a ideia.

## Aprovação
Marque `concluido`, diga quantos aprendizados ficaram anotados, faça commit e push e sugira `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca gastar créditos sem o "sim" para aquele custo.
- Nunca mover, renomear ou apagar arquivos do projeto.
- Falar com a pessoa em português, de forma curta.
