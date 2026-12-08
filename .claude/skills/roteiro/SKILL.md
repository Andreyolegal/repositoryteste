---
name: roteiro
description: "Escreve o roteiro do vídeo a partir da ficha da engenharia reversa: texto novo (sem copiar o criador), gancho forte, mais de 60 s falados, fatos conferidos com fonte, e a versão escrita para a voz (com a pronúncia). Use em /roteiro, depois da /engenhariareversa."
---

# roteiro

Esta etapa escreve um texto novo, no jeito do COLFTER, com os fatos conferidos. Ela entrega o roteiro para aprovar e a versão escrita para a voz. Não gera a narração.

- **Lê:** o `ficha.md` e o bloco `ficha`, o perfil (`estilo-roteiro.md`) e os roteiros anteriores em `.edicao/roteiros/` (para não repetir gancho e CTA).
- **Escreve:** `.edicao/roteiros/<slug>.md`, `.edicao/roteiros/<slug>-texto-voz.txt` e o bloco `roteiro` no estado (as frases numeradas, cada uma com a legenda e o falado, e as pausas).
- **Próximo passo:** `/narracao`.

Se a ficha não estiver `concluido`, pare e sugira terminá-la.

## Ofício
- **Conferir antes de escrever.** Cada fato da ficha é buscado em fontes: guias, wikis, notícias e posts oficiais. Há três casos:
  - as fontes concordam: é fato;
  - só uma fonte diz: entra com cuidado ("um guia diz…") ou fica de fora;
  - as fontes discordam: o vídeo não afirma nada.

  Anote tudo no `.md`, com link. Fato não conferido nunca entra como certeza.
- **Gancho em 1 a 3 s:** a promessa ou a curiosidade já na primeira frase, com número ou medo de perder quando couber.
- **Duração:** a voz precisa passar de ~58 s, para o vídeo passar de 60 s (o final soma ~3 s). A voz grátis fala ~2,4 palavras por segundo: conte antes.
- **Frases curtas**, uma ideia por frase, faladas como numa conversa. Sem "olá, pessoal".
- **Final:** um CTA com uma pergunta fácil de responder ou uma palavra para comentar, mais o "segue pra mais…". Numa série, chamar a próxima parte.
- **Texto novo:** a estrutura pode vir do exemplo; as frases, não.
- **Versão para a voz** (`-texto-voz.txt`): o que a voz lê, escrito do jeito que deve soar ("gê tê á seis", números por extenso, nomes em inglês aportuguesados). A legenda continua com a grafia normal. O par (legenda, falado) de cada frase fica no bloco `roteiro`.
- **Pausas:** marcar onde a voz respira mais (depois do gancho e antes da revelação).
- **Pessoas reais:** só o que é público e foi conferido. Nada que soe como acusação sem fonte.
- **Vídeo animado por IA:** junte ao `.md` um plano de cenas (o que aparece em cada frase), como no `hacker-gta6.md`. Os prompts ficam para a etapa `/imagens`.

## Perfil
`estilo-roteiro.md` traz a estrutura, o tamanho, os ganchos e os CTAs que já funcionaram e a escrita para a voz.

## Passo a passo
1. Rode o status.
2. Pesquise os fatos na web e anote a fonte de cada um.
3. Escreva o roteiro (o texto da legenda) e calcule a duração.
4. Escreva a versão para a voz.
5. Grave o `.md` no formato dos anteriores:
   - o formato do vídeo;
   - o texto como aparece na legenda;
   - os fatos conferidos, com links;
   - o que mudou em relação ao exemplo, e por quê;
   - as notas de pronúncia.

   Grave também o `-texto-voz.txt` e o bloco `roteiro`.

## Resumo no chat
O texto inteiro (ele é curto), a duração estimada e os fatos que ficaram de fora ou foram suavizados, com o motivo. Marque `aguardando_aprovacao`.

## Revisão
- Por frase: "f3 mais curta", "troca o gancho".
- Depois de cada ajuste, recalcule a duração e anote os aprendizados.
- Se o roteiro mudar depois da narração, avise que a narração e as etapas seguintes precisam ser refeitas.

## Aprovação
Marque `concluido`, diga quantos aprendizados ficaram anotados, faça commit e push e sugira `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca mover, renomear ou apagar arquivos do projeto.
- Falar com a pessoa em português, de forma curta.
