# Roteiro: "A moeda do busão" (vídeo animado, estilo Pixar, com o avatar da pessoa)

- **Formato:** animação 3D no estilo Pixar feita por IA, vertical 9:16, sem gameplay. A história é contada pelo diálogo, com legenda nas falas.
- **Base:** a fórmula do reel de exemplo (ficha em `.edicao/videos/manobrista/ficha.md`): começo, meio, reação, virada e o protagonista satisfeito no fim. Os personagens, o lugar e as falas são novos.
- **Protagonista:** o **avatar que a pessoa já criou**. Ele não está no Higgsfield conectado nem em `marca/`, então a pessoa manda a imagem antes da etapa `/imagens`. No vídeo, ele se chama **Zion** (nome escolhido pela pessoa em 13/12).
- **Bia e Thiago são inventados.** Não são baseados em ninguém de verdade, nem nas fotos que a pessoa já mandou.
- **Vozes** (grátis, na CPU, decididas na `/narracao`):
  - Zion: a cópia da voz da pessoa (como no humilde_exibido), se ela quiser de novo;
  - Bia: uma voz feminina;
  - Thiago: uma voz debochada.
- **Duração estimada:** 141 palavras faladas (~59 s) mais ~10 s de cenas sem fala, ou seja, **~68 s**. Passa de 60 s. Há também uma versão curta de ~30 s, igual ao exemplo (veja no fim).

## Versão final em diálogo (13/12): é esta que vale
Pedido da pessoa: **sem balões e sem legenda**, animação 3D no estilo Pixar e as falas com voz.
- **Vozes (Chatterbox, licença MIT, uso comercial liberado):**
  - Zion: a cópia da voz da pessoa;
  - Thiago: a voz padrão do Chatterbox, masculina;
  - Bia: a voz "Dora" do Kokoro (Apache 2.0), que não copia ninguém, usada como base no Chatterbox e afinada 2,5 semitons para cima.
- **"Zion" se fala "Záion"** (resposta da pessoa em 13/12).
- **Começo:** a cena do término vem da imagem que a pessoa mandou, animada em 2.5D, e substitui as falas 1 a 5 da versão antiga.
- **"Três anos depois":** o Zion fala depois da montagem. Não tem cartão escrito.
- **Fim:** o carro amarelo não existe mais na história, então as falas 17 e 18 viraram "E aquele terno chique?" e "Era... alugado.", porque o Thiago aparece de terno no término.
- **Imagens:** FLUX.2 Klein 4B, aqui na CPU, com recortes da imagem de exemplo como referência dos personagens (plano em `.edicao/scripts/flux/`). São 24 cenas: s08_moeda, m01_trabalho, m02_estudo, m03_brigadeiro, m04_celular, m05_programa, m06_levanta, m07_empresa, b01_bia_porta, b02_carro, b03_bia_uau, b05_bia_evoce, b06_zion_oi, b07_bia_flerte, b08_zion_relogio, b09_thiago_corre, b10_thiago_congela, b11_bia_aponta, b12_bia_bracos, b13_thiago_alugado, b14_chave_moeda, b15_zion_entra, b16_zion_satisfeito, b17_zion_cta.
- **Arquivos:** o texto falado está em `manobrista-texto-voz.txt` e as vozes e emoções de cada fala em `manobrista-falas.json`.

1. **BIA:** Não te quero mais, Zion.
2. **ZION:** Bia... por favor. Eu faço qualquer coisa.
3. **BIA:** Olha pra você. Chinelo, roupa rasgada...
4. **BIA:** Eu troquei você por ele!
5. **THIAGO:** Foi mal, parceiro. Ela merece coisa melhor.
6. **THIAGO:** Toma. Pro busão.
7. **ZION:** Pode rir. Um dia vocês vão lembrar desse dia.
8. **ZION:** Naquele dia, eu guardei essa moeda.
9. **ZION:** Trabalhei de dia. Estudei de madrugada.
10. **ZION:** Vendi brigadeiro, consertei celular, aprendi a programar.
11. **ZION:** Caí, levantei... e abri a minha própria empresa.
12. **ZION:** E eles lembraram... três anos depois.
13. **BIA:** Meu Deus... uma Lamborghini!
14. **BIA:** Zion?! É você?
15. **ZION:** Oi, Bia. Quanto tempo.
16. **BIA:** Nossa, você tá diferente... A gente podia conversar, né?
17. **ZION:** Agora não dá. Tô esperando o manobrista.
18. **THIAGO:** Boa noite, senhor! Posso estacionar pro senhor?
19. **BIA:** Thiago?! Você é manobrista?
20. **BIA:** E aquele terno chique?
21. **THIAGO:** Era... alugado.
22. **ZION:** Toma. Pro busão.
23. **ZION:** E cuidado com o carro, que esse aqui é meu.
24. **ZION:** Comenta MOEDA se você já foi trocado... e segue pra mais histórias.

## Personagens e lugares
- **ZION:** o avatar da pessoa. No começo: moletom cinza com capuz, mochila velha, segurando dois sorvetes de palito. No fim: terno azul-marinho, sem gravata, relógio discreto, calmo, com meio sorriso.
- **BIA:** moça de uns 22 anos, cabelo castanho comprido e ondulado, vestido rosa claro. É simpática, mas interesseira.
- **THIAGO:** rapaz de uns 25 anos, com topete, óculos escuros e camisa de botão aberta. No começo aparece num conversível amarelo, sem logo, que no fim descobrimos ser de um cliente. No fim usa colete vermelho de manobrista, com crachá e boné.
- **Visual dos personagens (13/12):** segue a imagem de exemplo do término que a pessoa mandou. O Zion pobre usa camiseta verde rasgada e calça marrom rasgada. A Bia, de cabelo escuro comprido e ondulado, usa vestido vermelho e brinco dourado. O Thiago usa terno azul e segura flores. O término da imagem (`manobrista-cena-termino-voz.md`) substitui as falas 1 a 5.
- **Lugar 1:** um ponto de ônibus de bairro no fim da tarde, com luz dourada que depois vira uma chuva fina.
- **Lugar 2:** a entrada de um restaurante chique à noite, com luzes quentes, tapete e a placa do manobrista (sem letras).
- **O carro do fim:** um superesportivo verde-limão no estilo de uma Lamborghini, com portas que sobem. Na imagem, sem logo nem nome de marca. Só a fala diz "Lamborghini".
- **Estilo** (igual ao exemplo): luz dourada e quente, fundo desfocado, closes com expressões exageradas e câmera quase parada. A cena muda pelo corte.

## Texto (como aparece na legenda)
1. **BIA:** Desculpa, Zion... mas eu vou ficar com o Thiago.
2. **ZION:** O Thiago? Mas por quê?
3. **BIA:** Ele tem carro. E você anda de ônibus.

   *(buzina: o conversível amarelo para no ponto)*
4. **THIAGO:** Bora, gata! Deixa o pobre aí no ponto.
5. **THIAGO** *(joga uma moeda)*: Toma. Pro busão.

   *(sem fala, 2 s: o carro vai embora. O Zion fica sozinho no ponto, com a moeda na mão; a chuva começa e os sorvetes derretem.)*
6. **ZION** *(voz por cima)*: Naquele dia, eu guardei essa moeda.
7. **ZION** *(montagem)*: Trabalhei de dia. Estudei de madrugada.
8. **ZION** *(montagem)*: Vendi brigadeiro, consertei celular, aprendi a programar.
9. **ZION** *(montagem)*: Caí, levantei... e abri a minha própria empresa.

   *(card "3 ANOS DEPOIS". Sem fala, 3 s: a Bia na porta do restaurante, olhando o celular. Um ronco de motor; o superesportivo verde para na frente.)*
10. **BIA:** Meu Deus... uma Lamborghini!

    *(sem fala, 2 s: as portas sobem e o Zion desce de terno, em câmera lenta.)*
11. **BIA:** Zion?! É você?
12. **ZION:** Oi, Bia. Quanto tempo.
13. **BIA:** Nossa, você tá diferente... A gente podia conversar, né?
14. **ZION:** Agora não dá. Tô esperando o manobrista.
15. **THIAGO** *(chegando correndo, de colete)*: Boa noite, senhor! Posso estacionar pro senhor?

    *(sem fala, 2 s: o Thiago reconhece o Zion e congela. A Bia olha para o Thiago, chocada.)*
16. **BIA:** Thiago?! Você é manobrista?
17. **BIA:** E aquele carro amarelo?
18. **THIAGO** *(sem graça)*: Era... de um cliente.
19. **ZION** *(põe a chave e a moeda na mão dele)*: Toma. Pro busão.
20. **ZION:** E cuidado com o carro, que esse aqui é meu.

    *(sem fala, 2 s: o Zion entra no restaurante e sorri de olhos fechados, satisfeito, como o bebê do exemplo.)*
21. **ZION** *(olhando para a câmera)*: Comenta MOEDA se você já foi trocado... e segue pra mais histórias.

## O que mudou em relação ao exemplo, e por quê
- **A fórmula é a mesma, com outra história:** a situação que todo mundo entende (levar um fora), a virada no fim (o "rico" era o manobrista) e o protagonista satisfeito no último plano.
- **A moeda amarra o começo com o fim.** O Thiago humilha com "Toma. Pro busão", e o Zion devolve a mesma moeda com a mesma frase. É a "frase devolvida" que funcionou no humilde_exibido, e a palavra do CTA.
- **Segunda virada:** o carro amarelo do começo nunca foi do Thiago. Era de um cliente.
- **A montagem da superação** dá ao vídeo o "por que torcer" e faz ele passar de 60 s.
- **Tem legenda nas falas** (o exemplo não tem), para quem assiste sem som.

## Fatos conferidos
É ficção: o vídeo não cita preço nem pessoa real. A marca "Lamborghini" aparece só na fala. Na imagem, o carro não tem logo.

## Notas de pronúncia
- "Zion" se fala "Záion" (confirmado pela pessoa em 13/12) e "Lamborghini" se fala "Lamborguíni".
- "busão" e "MOEDA" ficam normais.
- As falas são conferidas pelo Whisper depois da geração (`voz/confere_falas.py`).

## Plano de cenas
- **Total:** 30 tomadas.
- **L:** a boca precisa mexer com a voz (vídeo com sincronia labial).
- **V:** precisa de movimento (vídeo sem sincronia).
- **Z:** dá para fazer com a imagem parada e um zoom lento, sem gastar vídeo. A montagem é toda Z, o que barateia a geração.

| Tomada | Fala | O que aparece | Tipo |
|---|---|---|---|
| A01 | 1 | close da Bia no ponto de ônibus, na luz dourada, com cara de culpa | L |
| A02 | 2 | close do Zion confuso, segurando dois sorvetes | L |
| A03 | 3 | a Bia dá de ombros e aponta para a rua | L |
| A04 | buzina | o conversível amarelo para no ponto; o Thiago baixa os óculos | V |
| A05 | 4 | o Thiago debochado, com o braço para fora do carro | L |
| A06 | 5 | a moeda girando no ar, em câmera lenta | V |
| A07 | 5 | close: a moeda cai na mão do Zion | Z |
| A08 | pausa | o carro vai embora; o Zion sozinho no ponto, a chuva começa, os sorvetes derretem | V |
| A09 | 6 | close do Zion olhando a moeda, decidido | Z |
| M01 | 7 | o Zion carregando caixas sob o sol, suado | Z |
| M02 | 7 | o Zion estudando de madrugada, com luminária e café | Z |
| M03 | 8 | o Zion vendendo brigadeiro numa banquinha | Z |
| M04 | 8 | o Zion consertando celular e programando no notebook, com gráficos | Z |
| M05 | 9 | o Zion escorrega numa poça, levanta e chega num escritório de vidro com a placa dele (sem letras); a moeda guardada numa caixinha na mesa | Z |
| CARD | — | "3 ANOS DEPOIS" | card |
| B01 | pausa | a Bia na porta do restaurante, à noite, olhando o celular | Z |
| B02 | motor | plano baixo: o superesportivo verde chega e as portas sobem | V |
| B03 | 10 | close da Bia de boca aberta | L |
| B04 | pausa | o Zion desce de terno, em câmera lenta | V |
| B05 | 11 | a Bia surpresa, com a mão na boca | L |
| B06 | 12 | close do Zion com meio sorriso | L |
| B07 | 13 | a Bia se insinuando, enrolando o cabelo | L |
| B08 | 14 | o Zion olha para o lado, para a placa do manobrista | L |
| B09 | 15 | o manobrista chega correndo, de colete vermelho: é o Thiago | L |
| B10 | pausa | o Thiago congela; a Bia e o Thiago se olham | V |
| B11 | 16 e 17 | close da Bia chocada (o "plano da mãe" do exemplo) | L |
| B12 | 18 | o Thiago sem graça, suando | L |
| B13 | 19 | close: a chave e a moeda caem na mão do Thiago | Z |
| B14 | 20 | por cima do ombro: o Zion já indo para a porta, falando sem virar | V |
| B15 | pausa e 21 | o Zion à mesa sorri de olhos fechados, depois olha para a câmera | L |

## Versão curta (~30 s, igual ao exemplo)
- **Falas:** 1, 3, 4, 5, o card "3 ANOS DEPOIS", 10, 11, 14, 15, 16, 18, 19 e 20.
- **Tomadas:** A01, A03, A04, A05, A06, A07, CARD, B02, B03, B04, B05, B08, B09, B11, B12, B13 e B14.
- Fica de fora a montagem da superação, e o fim é o "Toma. Pro busão" devolvido.
- Não conta para o Creator Rewards, porque tem menos de 60 s.

## Para a etapa `/imagens`
- **A imagem do avatar** entra como referência do Zion em todas as tomadas (no Higgsfield, salva como "Element").
- **As fichas da Bia e do Thiago** saem primeiro (de frente e de lado), para os rostos ficarem iguais em todas as cenas.
- **Custo:** o preço exato sai antes de gerar qualquer coisa. Hoje o Higgsfield conectado tem 0,25 crédito.
