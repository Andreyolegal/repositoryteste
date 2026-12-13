# Cena do término: roteiro para gerar as vozes

Imagem de base: a cena Pixar do término enviada pela pessoa em 13/12. Bia, de vestido vermelho, aponta para o Colfter, que está ajoelhado e chorando. O Thiago, de terno azul, segura as flores.

Serve como abertura de "A moeda do busão" (`manobrista.md`) e substitui as falas 1 a 5 de lá. Também funciona sozinha como "parte 1".

- **Personagens:** Bia e Thiago são inventados. O Colfter é o rapaz ajoelhado, o protagonista.
- **Duração:** cerca de 24 s de falas, mais 2 s do cartão final.

## As falas

| # | Quem | Emoção / ação | Legenda (balão) | Texto para a voz |
|---|---|---|---|---|
| 1 | Bia | fria, decidida, apontando | Não te quero mais, Colfter. | Não te quero mais, Cólfter. |
| 2 | Colfter | chorando, voz embargada | Bia... por favor. Eu faço qualquer coisa. | Bia... por favor. Eu faço qualquer coisa. |
| 3 | Bia | debochada, rindo | Olha pra você. Chinelo, roupa rasgada... | Olha pra você. Chinelo, roupa rasgada... |
| 4 | Bia | animada, abraçando o Thiago | Eu troquei você por ele! | Eu troquei você por ele! |
| 5 | Thiago | convencido, sorriso torto | Foi mal, parceiro. Ela merece coisa melhor. | Foi mal, parceiro. Ela merece coisa melhor. |
| 6 | Thiago | rindo, joga uma moeda no chão | Toma. Pro busão. | Toma. Pro busão. |
| 7 | Colfter | baixinho, firme, parando de chorar | Pode rir. Um dia vocês vão lembrar desse dia. | Pode rir. Um dia vocês vão lembrar desse dia. |
| 8 | Colfter (narração, voz por cima) | calmo, misterioso | E eles lembraram... três anos depois. | E eles lembraram... três anos depois. |

**Cartão final (só texto):** "PARTE 2" e "Comenta MOEDA".

## Vozes

- **Bia:** voz feminina jovem, debochada.
- **Thiago:** voz masculina, convencida, um pouco mais grave.
- **Colfter:** voz masculina jovem. Sugestão: a cópia da voz da pessoa no Chatterbox, que precisa do "sim" dela.

## Versão para o ElevenLabs v3 (com as marcas de emoção)

Cole uma fala por vez, com a voz do personagem. As marcas entre colchetes ficam em inglês, porque o modelo entende melhor.

```
BIA:     [cold] Não te quero mais, Cólfter.
COLFTER: [crying] Bia... [sobbing] por favor. Eu faço qualquer coisa.
BIA:     [mocking laugh] Olha pra você. Chinelo, roupa rasgada...
BIA:     [excited] Eu troquei você por ele!
THIAGO:  [smug] Foi mal, parceiro. Ela merece coisa melhor.
THIAGO:  [laughs] Toma. Pro busão.
COLFTER: [quietly, determined] Pode rir. Um dia vocês vão lembrar desse dia.
COLFTER: [calm, mysterious] E eles lembraram... três anos depois.
```

## Versão para o Chatterbox (sem marcas)

Mesmo texto da coluna "Texto para a voz". A emoção vem do ajuste `exag`:

| Fala | exag | cfg |
|---|---|---|
| Bia (1, 3 e 4) | 0,7 | 0,35 |
| Colfter (2) | 0,8 | 0,3 |
| Colfter (7 e 8) | 0,5 | 0,5 |
| Thiago (5 e 6) | 0,65 | 0,4 |

## Tempos da animação (prévia)

A prévia foi montada com estes tempos estimados. Com as vozes prontas, os cortes se ajustam ao tempo real de cada fala.

| Tomada | Tempo | O que mostra |
|---|---|---|
| 1 | 0,0–2,6 s | Bia aponta (aproximação lenta), fala 1 |
| 2 | 2,6–6,4 s | close do Colfter chorando (soluço e lágrimas), fala 2 |
| 3 | 6,4–9,3 s | close da Bia rindo, fala 3 |
| 4 | 9,3–11,6 s | Bia apontando e o Thiago ao lado, fala 4 |
| 5 | 11,6–14,6 s | close do Thiago com as flores, fala 5 |
| 6 | 14,6–17,0 s | a moeda cai no chão perto do Colfter, fala 6 |
| 7 | 17,0–21,0 s | close do Colfter, que para de chorar, fala 7 |
| 8 | 21,0–26,0 s | escurece, narração e cartão "PARTE 2" |
