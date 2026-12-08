# Estilo de som — cidade-neon

Origem: a receita de som do `render_*.py`, a mesma em todos os vídeos aprovados de 25/11 a 04/12/2026 (está em `.edicao/scripts/exemplo-corrida-yago/render_cor.py`). Isto é tendência, não regra; as regras técnicas (nível, sincronia) são firmes.

## Voz
- **ElevenLabs**, quando há créditos. A voz já usada foi a Jhony Tygas, no modelo eleven_v4 com tags de emoção (vídeo do Jon Vlogs). A pessoa também pode gerar no site e mandar o MP3.
- **Piper**, a voz grátis, quando não há créditos: `pt_BR-faber-medium` com `--length-scale 0.86`, 0,12 s entre as frases, pausas maiores marcadas no roteiro (de 0,25 a 0,35 s) e o filtro do `narra.py`. É a voz desde o vídeo do advogado.

## Trilha (própria, sintetizada no script)
- Batida de 120 BPM (um pulso a cada 0,5 s): um bumbo grave que cai de ~125 para 45 Hz, um baixo de 49 Hz pulsando e um chimbal de ruído acima de 7 kHz no contratempo. Volume da trilha em 0,30.
- Ducking pela voz (sidechain): limiar 0,05, razão 6, ataque de 5 ms, release de 250 ms.
- A voz é estendida com silêncio até o fim do vídeo antes do ducking, e tudo termina com fade de 0,8 s (vídeo da corrida do Yago).

## Efeitos
- **Whoosh em cada troca de cena:** ruído rosa numa banda de 2,5 kHz, com o pico no corte (ele começa 0,18 s antes) e nível 0,4.
- **Riser antes do clímax:** ruído acima de 1,2 kHz subindo por 2 s até a revelação.
- **Impacto na revelação principal:** um seno de 42 Hz com decaimento. É o maior som do vídeo.
- **Moedas e brilho no dinheiro:** um arpejo de 1568, 2093, 2637 e 3136 Hz, com 70 ms entre as notas.
- **Mensagem ou notificação:** um "plim" duplo de 1320 e 1760 Hz.

## Níveis
- Os efeitos ficam abaixo da voz. Só o impacto da revelação chega perto dela.
- A mixagem leva +1 dB e um limitador em 0,92.
- O final fica em −14 LUFS, com pico de −1,2 dBTP (`som/fin.sh`).
