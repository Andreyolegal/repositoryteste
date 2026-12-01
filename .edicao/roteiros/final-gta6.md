# Montagem: "O final do GTA 6" (formato do exemplo: quadrado, só música)

O vídeo de exemplo é do TikTok @lazkkj: 20 s, quadrado, com as cenas do final e uma música, sem narração. A pessoa pediu primeiro a edição de sempre, com roteiro e voz. Depois escolheu "igual ao exemplo, só música" e pediu que o vídeo fosse original e com edição para viralizar.

## Limpeza (sem IA, sem borrão)
O exemplo tem três coisas a tirar, todas na parte de baixo: a marca "LAZKKJ" no canto, uma marca transparente no centro (y 900–990) e a legenda do jogo em inglês ("Three... two... one... jump."). O quadro usa só o recorte 880×880 de cima (x 100–980, y 0–880), ampliado para 2160.

## Edição própria
- **Ritmo e cenas:** a ordem das cenas segue o final. Os momentos de emoção (o pulo, a queda, o rosto no chão, o abraço, o menino e os três indo embora) passam em câmera lenta de 0,5×. Como a fonte é de 60 fps, a lentidão sai sem quadro repetido. Na passagem de tempo entra um respiro preto com "Um tempo depois...".
- **Textos:** os textos que contam a história ficam no topo, em rosa: "ELA PULOU...", "...MAS ELE FICOU PRA TRÁS", "ELA SUMIU NA ÁGUA", "E A POLÍCIA PEGOU ELE", "PRESO.", "ELE SAIU...", "E ELA TAVA ESPERANDO COM O FILHO" e "OS TRÊS, JUNTOS.". As legendas em português ficam embaixo: "Três... dois... um...", "Pula.".
- **Efeitos:** o título "O FINAL DO GTA 6" e o "ALERTA DE SPOILER" aparecem já no primeiro quadro. Tem clarões no pulo e na foto da ficha, zoom nas batidas, tremida quando a polícia pega o Jason, uma cor própria e a pergunta final em cima da última cena, sem tela preta, para o vídeo emendar no começo.
- **Trilha:** própria, gerada aqui: piano em arpejo, pad e baixo (Am F C G | Am Em F C | G Am), com reverb, batidas nos momentos fortes, sons que crescem antes do pulo e do reencontro e batidas de coração no final feliz. Fica em −14 LUFS.

## O que foi conferido sobre o final
- **O que confere:** confere com o que aparece no vídeo e com guias publicados depois do lançamento. Na última missão, Jason e Lucia ficam encurralados numa ponte. Num dos finais, a Lucia pula e o Jason é pego pela polícia e preso. Um tempo depois, os dois aparecem juntos com o filho dela. No outro final ("não se render"), os dois morrem na ponte.
- **O que não foi usado:** os guias discordam sobre detalhes do epílogo, como quantos anos se passam e se é uma visita na prisão. Esses detalhes ficaram de fora.

## Ferramentas
`build_final.py` (no rascunho da sessão) monta o filtro do FFmpeg e a trilha. A narração com a voz grátis (Piper) chegou a ser gerada, mas não entrou, porque a pessoa preferiu só música.
