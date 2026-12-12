# Ficha: "O manobrista" (manobrista)

Feita em 12/12/2026 a partir do vídeo que a pessoa mandou. Ela quer **um vídeo igual, no mesmo estilo**, mas com outra história: um jovem é trocado pela namorada, volta rico numa Lamborghini, e o namorado dela é o manobrista.

## O vídeo de exemplo
- **Origem:** arquivo enviado pela pessoa (é um reel do Instagram, com a marca **@HelloTinyOllie**).
- **Duração e formato:** 31,1 s, 720×1280 (9:16), 24 fps (taxa variável; os quadros foram extraídos a 30 fps fixos), AAC estéreo.
- **Som:** −13,4 LUFS. Tem diálogo dublado em português, um fundo baixinho entre as falas (cerca de −30 dB) e uma música mais alta no final (27,5–31 s).
- **Tipo:** animação 3D por IA, **estilo Pixar**. Não é gameplay, então nenhuma imagem dele é aproveitada: o nosso vídeo é gerado do zero.
- **Marcas:** "@HelloTinyOllie" embaixo, no centro, em todos os quadros; o ícone do Instagram no alto, à direita; e o cartão final com o logo do Instagram (27–31 s).

## A história do exemplo (para entender o ritmo, não para copiar)
| Tempo | Parte | O que acontece |
|---|---|---|
| 0,0–5,5 | **Começo** | Bebê na cadeirinha com o celular tocando, a mãe lavando louça de costas. "Mãe, seu marido está te chamando." "Atende, bebê." "O que eu digo?" "Diz o que eu sempre digo." |
| 6,7–18,6 | **Meio** | Closes do bebê ao telefone, cada vez mais bravo: "Onde você está agora? Vem pra casa agora! Você tem 10 minutos!" |
| 18,6–20,2 | **Pausa** | O bebê de braços cruzados, revirando os olhos. |
| 20,2–24,8 | **Reação** | A mãe se vira, chocada. |
| 22,7–26,2 | **Virada** | "Não é isso que eu digo?" "Sim, é." A piada é que o bebê imita a mãe. |
| 24,8–31,1 | **Fim** | O bebê sorri de olhos fechados, satisfeito. Depois vem o cartão do Instagram. |

São **18 planos em 31 s** (1,7 s em média). Os cortes ficam em 2,9 · 4,4 · 5,5 · 6,7 · 11,5 · 13,2 · 13,9 · 14,9 · 16,3 · 16,7 · 17,2 · 17,4 · 18,3 · 18,6 · 20,2 · 24,8 · 27,1 s.

## Por que prende
- **Situação conhecida, com uma virada.** Todo mundo entende a cena em 2 s, e o final troca o sentido do que veio antes.
- **Rostos exagerados em close.** Olhos enormes, sobrancelha franzida, boca aberta: a emoção muda a cada corte.
- **Falas curtas.** Cada frase cabe em 1 a 2 s e diz uma coisa só.
- **A reação de quem assiste dentro da cena.** O plano da mãe chocada é o "momento de rir".
- **O final com o personagem satisfeito** fecha a história sem precisar explicar.

## O estilo visual (o que copiar)
- 3D estilo Pixar: pele lisa e rosada, olhos grandes e brilhantes, cabelo volumoso, roupas com textura de tricô e crochê.
- Luz dourada de janela, quente e suave, com o fundo desfocado (pouca profundidade de campo).
- Cores claras e quentes: creme, rosa, verde-oliva e madeira.
- Câmera quase sempre parada, em close ou plano médio, na altura dos olhos. A cena muda pelo corte, não pelo movimento.

## O que não copiar
- Os personagens, a cozinha, as falas e a marca @HelloTinyOllie.
- O vídeo tem 31 s. O padrão do canal pede **mais de 60 s** (regra do Creator Rewards). Ver a decisão abaixo.

## Ideias para o nosso vídeo (a história pedida)
Personagens inventados (nenhuma pessoa real), no mesmo estilo Pixar:
- **Lucas**, o jovem humilde: moletom cinza e mochila.
- **Bia**, a namorada.
- **Thiago**, o "cara do carrão", que no fim é o manobrista.

**Estrutura proposta** (com a mesma lógica do exemplo: começo, meio, reação, virada e fim satisfeito):
1. **Gancho (0–3 s):** Bia larga o Lucas na parada de ônibus. "Desculpa, Lucas… o Thiago tem carro." Thiago buzina num esportivo.
2. **O fundo do poço:** Lucas sozinho, na chuva, olhando o ônibus.
3. **A superação (montagem rápida):** estudando de madrugada, fazendo entregas, programando no notebook, guardando moedas. Aparece o card "3 ANOS DEPOIS".
4. **A volta:** um restaurante chique à noite. Uma Lamborghini para na porta, as portas sobem, e o Lucas desce de terno.
5. **A virada:** o manobrista que corre para pegar a chave é o **Thiago**, de uniforme. Bia está na fila, chocada (o "plano da mãe").
6. **A piada final:** Bia: "Thiago… aquele carro não era seu?" Thiago, sem graça: "Era… de um cliente." Lucas entrega a chave: "Cuidado que esse aqui é meu, viu?"
7. **Fim satisfeito:** Lucas sorri de olhos fechados (como o bebê) e entra no restaurante. Depois vem o "comenta" do canal.

**Vozes:** dubladas, como no exemplo. O caminho grátis já testado é o Chatterbox (`voz/dialogo.py` do humilde_exibido), com uma voz diferente para cada personagem. A cópia da voz da pessoa só entra se ela quiser de novo neste vídeo.

## O que a pessoa precisa decidir
1. **Duração:** **~30 s, igual ao exemplo** (cerca de 10 planos), ou **mais de 60 s**, o padrão do canal para o Creator Rewards (cerca de 18 planos).
2. **Onde gerar as imagens e o movimento:**
   - **Higgsfield (pago):** o saldo hoje é **0,25 crédito** (plano grátis, conferido em 12/12). A estimativa pelos preços de 11/12 (2 créditos por imagem e cerca de 7,5 por vídeo de 5 s) é de **~95 créditos para 30 s** e **~170 para 60 s**. O preço exato sai no plano de cenas, antes de gerar qualquer coisa.
   - **Google Colab (grátis):** modelos abertos (FLUX Klein para as imagens, LTX ou Wan para o movimento e a boca), rodando com a conta Google da pessoa. É mais lento e precisa de uma GPU do Colab.

## Próximo passo
`/roteiro`: as falas, o plano de cada cena e os prompts, depois das decisões acima.
