# Roteiro: "O entregador e o hipercarro", versão de 10 s (animação estilo Pixar)

- **Formato:** animação 3D no estilo Pixar, feita por IA, vertical 9:16, com 10 s. É um plano só, sem cortes, e as falas têm legenda.
- **Base:** o roteiro longo (`humilde_exibido.md`), com os mesmos personagens, o mesmo lugar e o mesmo estilo. Esta é a versão curta, para testar o Higgsfield gastando pouco.
- **Orçamento:** no máximo 35 créditos no Higgsfield.
- **Vozes** (Chatterbox, grátis):
  - **entregador:** a voz da pessoa;
  - **exibido:** a voz padrão do Chatterbox;
  - as falas 2 e 3 já existem (são as falas 9 e 10 do vídeo longo). Só a fala 1 é nova.
- **Aviso:** com 10 s, o vídeo não passa da regra dos 60 s. Ele serve de teste e de chamada para o vídeo longo.
- **Arquivos:**
  - o texto falado está em `entregador_10s-texto-voz.txt`;
  - a faixa das vozes, com 10 s e pronta para subir no Higgsfield, está em `entregador_10s-narracao.flac`, e os tempos estão em `entregador_10s-tempos.json`.

## Texto e tempos (medidos na faixa das vozes)
| Tempo | Quem | Legenda |
|---|---|---|
| 0,0–2,5 s | Exibido | Ô, entregador! Isso aqui não é pro teu bolso. |
| 2,5–5,2 s | (sem fala) | Bip-bip: o hipercarro acende atrás deles e as portas sobem. |
| 5,2–7,2 s | Exibido | Pera... esse carro é teu?! |
| 7,4–8,9 s | Entregador | É. Paguei à vista. |
| 8,9–10,0 s | (sem fala) | O exibido fica de boca aberta, e os óculos escorregam. |

## Por que funciona
- **Gancho:** a provocação começa no primeiro segundo.
- **Virada:** é só imagem (o carro acende) e não precisa de fala.
- **Fecho:** a resposta curta do entregador fecha a piada.

## Notas de pronúncia
- O Whisper escreve "Pera" como "Espera", mas a voz diz "Pera". Isso foi conferido no espectro: não há som de "s".

## Plano (um plano só, de 10 s)
- **Quadro inicial:**
  - de noite, no estacionamento da hamburgueria;
  - na frente, à esquerda, o EXIBIDO encostado no esportivo vermelho, rindo e apontando para o entregador;
  - à direita, o ENTREGADOR ao lado da bicicleta, calmo, com a chave escondida na mão;
  - no fundo, no meio, o hipercarro preto fosco, apagado, quase sumindo na sombra.
- **Quadro final:**
  - o mesmo lugar, com a câmera um pouco mais perto;
  - o hipercarro aceso em ciano e com as portas abertas para cima;
  - o ENTREGADOR ao lado da porta, mostrando a chave;
  - o EXIBIDO com os óculos na ponta do nariz e a boca aberta.
- **Movimento:** a câmera se aproxima devagar. O vídeo vai de um quadro ao outro, com a boca de cada um acompanhando a própria voz.

## Prompts para o gerador (em inglês)
**Estilo (o mesmo do vídeo longo):**
> 3D animated feature film still, Pixar-like stylized characters, soft global illumination, subsurface scattering skin, cinematic night lighting with pink and cyan neon accents, wet asphalt reflections, palm trees, shallow depth of field, vertical 9:16 composition, no text, no letters, no logos, no watermark

**Quadro inicial** (`nano_banana_2_1`, 2k, 9:16):
> 3D animated feature film still, Pixar-like stylized characters, soft global illumination, subsurface scattering skin, cinematic night lighting with pink and cyan neon accents, wet asphalt reflections, palm trees, shallow depth of field, vertical 9:16 composition, no text, no letters, no logos, no watermark. The parking lot of a small burger restaurant at night, under a big neon sign shaped like a burger with no letters. Foreground left: a 25-year-old man as a stylized 3D animated character, with a bleached-blond swoop hairstyle, dark sunglasses at night, a shiny gold bomber jacket over a black tee, a thick silver chain and an oversized watch, leaning on a glossy red sports coupe with no badges, smug grin, pointing at the courier. Mid-ground right: a 25-year-old Brazilian man as a stylized 3D animated character, with warm brown skin, short curly black hair, light stubble, kind brown eyes and a calm half-smile, wearing a heather-grey hoodie, dark jeans, worn white sneakers and a lime-green insulated food-delivery backpack with no logo, standing next to his black bicycle with a small black key fob in his hand. Background center: a matte-black futuristic hypercar with no badges and no logos, parked in the shadows, all lights off, barely visible.

**Quadro final** (`nano_banana_2_1`, com o quadro inicial como referência):
> Same scene, same two characters, same camera, slightly closer. The matte-black hypercar now has its cyan LED headlights and cyan underglow on, and both doors are open upward. The courier stands beside the open door, holding the key fob up, with a relaxed smile. The man in the gold jacket is in the foreground with his sunglasses slid down to the tip of his nose, eyes wide and jaw dropped. 3D animated feature film still, Pixar-like stylized characters, soft global illumination, subsurface scattering skin, cinematic night lighting with pink and cyan neon accents, wet asphalt reflections, palm trees, shallow depth of field, vertical 9:16 composition, no text, no letters, no logos, no watermark.

**Vídeo** (`wan2_7`, 720p, 10 s, 9:16, com o quadro inicial, o quadro final e a faixa das vozes):
> One continuous shot with a slow push-in, Pixar-like 3D animation, expressive faces, consistent characters. 0-2.5 s: the man in the gold jacket leans on the red coupe and mocks the courier with a smug grin; he speaks the first line. 2.5-5.2 s: nobody speaks; the courier calmly raises the black key fob and clicks it; behind them the matte-black hypercar lights up with cyan headlights and underglow and its doors rise upward. 5.2-7.2 s: the man in the gold jacket turns, his sunglasses slide down his nose, and he speaks in disbelief. 7.4-8.9 s: the courier answers with a calm smile and a small shrug; only the courier speaks here. 8.9-10 s: the man in the gold jacket freezes with his jaw dropped. No text, no logos.

## Custo no Higgsfield (preços conferidos em 11/12/2026)
| O quê | Modelo | Créditos |
|---|---|---|
| Quadro inicial | `nano_banana_2_1`, 2k, 9:16 | 2 |
| Quadro final, feito a partir do inicial | `nano_banana_2_1` | 2 |
| Vídeo de 10 s com a boca sincronizada às vozes | `wan2_7`, 720p, 10 s | 15 |
| **Primeira tentativa** | | **19** |
| Reserva: mais uma tentativa do vídeo, se a primeira sair ruim | `wan2_7` | 15 |
| **Máximo** | | **34** |

- As vozes, a legenda, o som e a ampliação para 4K são grátis e feitos aqui.
- O saldo hoje é de 0,25 crédito. É preciso comprar pelo menos 19 créditos (35, para ter a reserva).
- **Por que o Wan 2.7:** é o modelo que gera o vídeo seguindo um áudio nosso (a sua voz), com a boca sincronizada, por 15 créditos.
  - O Seedance 2.0 Mini custa 10 créditos, mas não garante a boca acompanhando a sua voz.
  - O Kling 4.0 Flash custa 15 créditos, mas precisaria de mais 18 créditos de sincronização labial.
