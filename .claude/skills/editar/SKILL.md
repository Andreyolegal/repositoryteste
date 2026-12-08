---
name: editar
description: "Ponto de entrada da edição dos vídeos de GTA 6 do COLFTER (Reels, TikTok, Shorts). Começa um vídeo novo (link do vídeo de exemplo, arquivo ou tema), ou mostra onde um vídeo parou (etapas, pendências, alertas, aprendizados anotados) e abre a skill da etapa certa. Também aplica os aprendizados (/editar aprendizados). Use em /editar, ao começar ou retomar um vídeo, depois de um /clear, ou quando a pessoa perguntar em que pé está um vídeo."
---

# editar

Fluxo: `/engenhariareversa` → `/roteiro` → `/narracao` → `/imagens` (só se precisar) → `/cenas` → `/montar` → `/som` → `/entrega`

Antes de tudo, leia `regras-comuns.md` (nesta pasta), uma vez por sessão.

## /editar
1. **Qual vídeo:**
   - Veio um link, um arquivo ou um tema: é um vídeo novo (passo 2).
   - Veio o nome de um vídeo: é esse.
   - Não veio nada: rode `estado.py lista` e mostre os vídeos que não estão concluídos. Se só um estiver em andamento, proponha esse.
2. **Vídeo novo:**
   - Sugira o `<slug>` e diga numa linha de onde vem a imagem: do vídeo de exemplo, da gameplay da própria pessoa ou de cenas geradas por IA (vídeo animado).
   - Crie o projeto com `estado.py novo <slug>` e grave a origem: o link ou arquivo de exemplo, o tema e o tipo de imagem. O perfil é o `cidade-neon`. As etapas começam em `pendente`; `imagens` começa em `nao_precisa`, salvo em vídeo animado por IA.
   - Ofereça a `/engenhariareversa`. Sem vídeo de exemplo (vídeo a partir de uma pesquisa ou de uma ideia), ela vira a etapa de pesquisa.
3. **Status:** rode `estado.py <slug> status` e mostre de forma curta as etapas, as pendências, os alertas e quantos aprendizados estão anotados (as linhas `- [ ]` em `.edicao/aprendizados.md`).
4. **Próximo passo:** diga qual é e pergunte se segue. Com o "sim", abra a skill da etapa e siga as instruções dela.
   - Etapa em `aguardando_aprovacao`: o próximo passo é continuar essa mesma etapa, nunca pular.
   - Alerta de algo desatualizado (ex.: o roteiro mudou depois da narração): mostre primeiro e espere a decisão.
   - A pessoa pediu outra etapa: abra essa e avise o que ficou para trás.
5. **Uma etapa por vez.** Não encadear etapas sozinho e não dar `/clear` (isso é sempre da pessoa).
6. **Modelo:** lembre, numa linha, o modelo sugerido para a etapa. Trocar logo depois do `/clear` não custa nada.

| Etapa | Modelo sugerido | Por quê |
|---|---|---|
| `/editar`, `/entrega` | intermediário | encaminhar, conferir, textos curtos |
| `/engenhariareversa`, `/narracao`, `/imagens` | intermediário | quase tudo é script e conferência |
| `/roteiro`, `/cenas`, `/montar` | o mais capaz | erro aqui custa uma rodada inteira de revisão |
| `/som`, aplicar aprendizados | o mais capaz, esforço médio | gosto dentro de regras claras |

## /editar aprendizados
Siga a seção 7 das regras comuns.

## Primeira vez: o script de estado
Se `.edicao/scripts/estado.py` não existir, escreva-o antes de tudo, com a interface da seção 3 das regras comuns. Teste com um projeto de mentira na pasta temporária e anote o uso no `.edicao/scripts/README.md`.

O `projeto.json` começa assim:
```json
{
  "projeto": "<slug>",
  "perfil": "cidade-neon",
  "criado": "<aaaa-mm-dd>",
  "origem": {"exemplo": "<link ou arquivo>", "tema": "<…>", "imagem": "exemplo | propria | ia"},
  "etapas": {"engenhariareversa": "pendente", "roteiro": "pendente", "narracao": "pendente",
             "imagens": "nao_precisa", "cenas": "pendente", "montar": "pendente", "som": "pendente", "entrega": "pendente"},
  "pendencias": []
}
```

O `status` mostra três tipos de alerta:
- **Etapa desatualizada:** uma etapa concluída depende de outra que mudou depois (compare as datas `atualizado` dos blocos).
- **Arquivo sumido:** o estado cita um arquivo de trabalho que não existe mais (sessão nova). Diga que dá para refazer pelos scripts.
- **Pendência:** alguma pendência ainda aberta.

## Regras
- Não editar vídeo nem rodar scripts de etapa: isso é das skills de cada etapa.
- Nunca mover, renomear ou apagar arquivos do projeto.
- Falar com a pessoa em português, de forma curta.
