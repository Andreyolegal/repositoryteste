# Estilo de motion — cidade-neon

Origem: a referência 02, analisada na montagem (25/11/2026), e os vídeos aprovados até 04/12/2026. Os números vêm do motor (`.edicao/scripts/motor/cidade_neon.py`). Isto é tendência, não regra. Quando o perfil contraria o ofício (o `oficio-motion` da skill de montagem), vale o perfil.

## §1 Velocidade
- Cards entram com um pop elástico de ~0,3 s (ref 02).
- O conteúdo do outdoor troca a cada ~1,4 s quando a frase lista várias coisas (ref 02).
- O primeiro segundo é o mais denso: o título gigante neon entra já no quadro 0 (ref 02).

## §2 Curvas
- Pop de entrada: a curva `back` do motor (passa do ponto e volta, c = 1,9).
- Movimentos de câmera e de deslize: `ease` (cúbica de saída) e `eio` (suave nas duas pontas), ambas do motor.

## §3 Câmera virtual (a cidade)
- A câmera flutua sobre a cidade o tempo todo e nunca fica parada (ref 02).
- Nas trocas de passo, ela mergulha com rastros de velocidade (`streaks` do motor) (ref 02).

## §4 Troca de cena
- A troca de passo é um mergulho com rastros. A troca dentro de um passo é o conteúdo do outdoor mudando com o pop.
- Variar ao longo do vídeo: não usar o mesmo mergulho em todas as trocas.

## §5 Entradas e saídas
- No outdoor, entra primeiro um quadrado rosa e depois o conteúdo (ref 02).
- As etiquetas em pílula rosa entram na palavra dita (ref 02).

## Legenda
- Fica embaixo, a ~73% da altura, em Inter Bold de 66 px, com contorno escuro e sombra desfocada (motor).
- Acumula palavra por palavra, em grupos de até 4 palavras ou 22 caracteres. O grupo quebra na pontuação (motor).
- A palavra-chave do grupo fica em rosa e sublinhada (5 px). As palavras-chave vêm da lista `KEY` de cada vídeo; sem palavra-chave, vale a última palavra longa do grupo (motor).

## Cards
- Cards brancos de passo ("PASSO 1", "AJUSTE 2"), com o valor antigo riscado e o novo em verde (vídeo dos 4 ajustes).
- Na recompensa entra um leque de cenas; o lugar aparece num mapa em forma de planeta, com rota laranja e pino (vídeo da Porsche).
- Há também chamadas com linhas, moedas no dinheiro e brilhos "+" (ref 02).
- O card final de CTA ("COMENTA …") fica na tela até o fim, ~3 s depois da última palavra (no exemplo, `DUR` = voz + 3,2 s).

## Gameplay
- Aparece no outdoor, só na área nítida do trecho (decisão da montagem).
- Cada trecho termina antes do próximo corte do vídeo original (vídeo da garagem).
