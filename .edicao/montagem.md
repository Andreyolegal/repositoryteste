# Montagem do fluxo de edição

Fase atual: 4 (plano do fluxo) · Atualizado em 2026-12-04

## Ambiente
- Sistema: Linux (sessão na nuvem, temporária) · Python: 3.13 · FFmpeg: 6.1 · Node.js: 22 · Git: 2.43 · GPU: não
- Instalado nesta montagem: Piper (voz grátis pt-BR), faster-whisper (transcrição local), OpenCV, onnxruntime + LaMa (remoção de legenda queimada), fonte Anton
- Rede liberada no ambiente `repositoryteste`: Higgsfield (download/upload), Hugging Face (modelos), TikTok (baixar o vídeo de exemplo pelo link, com yt-dlp), ElevenLabs (baixar a narração gerada)

## Decisões (confirmadas na prática, em 4 vídeos)
- Revisão: **vídeo pronto (MP4)**, ajustes pelo chat
- Tipo e formato: Reels/TikTok/Shorts de curiosidades, dicas e easter eggs de GTA 6, vertical 9:16, 30 fps, **mais de 60 s** (regra do Creator Rewards)
- Pastas: ferramentas `.edicao/` neste repositório; roteiros em `.edicao/roteiros/`; marca em `marca/`
- Roteiro: **Claude escreve** a partir de um vídeo de exemplo (inspiração, sem copiar) → a pessoa aprova
- Narração: **ElevenLabs**, gerada pela pessoa no site (sem chave de API) e enviada em MP3; Piper como voz provisória
- Transcrição: faster-whisper `small` local, com tempo por palavra, **alinhada ao texto do roteiro** (corrige nomes como Hellspawn e Port Gellhorn)
- Gameplay: da própria pessoa (gravada sem legenda) ou do vídeo de exemplo com as legendas antigas apagadas
- Limpeza de legendas queimadas: máscara só das letras + preenchimento com quadros vizinhos alinhados; LaMa (IA) quando há fundo claro ou movimento
- Vídeo de exemplo de outro criador (sem borrão): o card mostra **só a área nítida** da gameplay, cortando a faixa borrada de cima (a borda é medida em cada trecho) e a área das legendas antigas. A IA entra só nos textos que ficam dentro dessa área (seta, marca do TikTok, falas no alto), com máscara justa e em resolução nativa. Os trechos com transição borrada do original ficam de fora.
- Trechos de gameplay de um vídeo de exemplo: cada trecho termina **antes do próximo corte do original**. Os cortes são achados pela diferença entre quadros vizinhos, para não piscar por alguns quadros uma cena que não tem a ver com a narração (no vídeo da garagem, o fim da cena do portão mostrava o carro branco com a etiqueta "Porsche rosa").
- Exportação: **4K (2160×3840)**. O render é feito em 1080×1920, a gameplay é extraída a 1,5× com nitidez, e a ampliação final usa lanczos + nitidez adaptativa (cas). H.264 com teto de 11 Mb/s, para ficar abaixo de 100 MB (limite do GitHub).
- Animação: estilo "cidade neon" (perfil abaixo), renderizado em Python/PIL + FFmpeg
- Som: trilha própria (batida 120 BPM com ducking), whoosh nos cortes, riser antes do clímax, impacto na revelação, moedas; **−14 LUFS**. A voz é estendida com silêncio até o fim do vídeo antes do ducking e a mixagem termina com um fade de 0,8 s, para o som não cortar nos últimos segundos.
- Entregas por vídeo: MP4 + capa 1080×1920 + descrição (TikTok/Reels/Shorts) + comentário para fixar
- Marca: COLFTER (avatar e logo em `marca/`); **sem marca d'água nos vídeos** (pedido da pessoa)
- Nomes: prefixo <a definir>; skill mestra /<a definir>

## Perfil: estilo "cidade neon" (referência 02)
- Cenário contínuo: cidade 3D vista de cima, horizonte curvo, céu roxo, torre rosa em degraus; a câmera flutua e mergulha com rastros de velocidade nas trocas de passo.
- Conteúdo em cards no outdoor do topo da torre (haste + feixe de luz), com entrada "quadrado rosa → conteúdo", pop elástico de ~0,3 s e troca a cada ~1,4 s.
- Título gigante neon no primeiro segundo (gancho visual).
- Cards brancos de passo ("AJUSTE 1", "PASSO 2"), com o valor antigo riscado e o novo em verde; etiquetas em pílula rosa sincronizadas com a voz.
- Leque de cenas nas recompensas, mapa como planeta com rota laranja, chamadas com linhas, moedas, brilhos "+" e mascote próprio (controle neon).
- Legenda embaixo (~73% da altura), Inter Bold, acumulando palavra por palavra, palavra-chave em rosa sublinhada.
- Card final de CTA ("COMENTA ...").

## Perfil: referência 01 (Porsche)
- Estrutura: gancho com promessa → passos numerados → recompensa → "salva esse vídeo" + "comenta X".

## Vídeos já feitos
- Porsche grátis (v7h), Satanás (v3 limpo), 4 ajustes (v1), cada um com capa e descrição.
- Hulk Vermelho: v1 (1080p, com remendos) e versão 4K sem borrões (área nítida + limpeza fina).
- Boato do NPC do Jon Vlogs (4K): contado como **boato**, não como fato. Mesma edição. A narração foi gerada pelo Claude direto na ElevenLabs (voz Jhony Tygas, eleven_v4, com tags de emoção). As legendas do exemplo ficavam em cima das pessoas, e a IA deixava mancha cinza, então o card mostra só a parte acima da legenda. Ficaram de fora a imagem de IA da Ana Castela e o vídeo do Speed. Tem cards novos: a frase do Jon, o menu de interação, "Ana Castela no mapa?", "A verdade" e o carimbo "SÓ BOATO".
- Relógio arco-íris (4K): mesma edição do Hulk. O exemplo tinha a tela dividida (rosto do criador e legenda em cima, gameplay embaixo), então o card usa só a gameplay abaixo da legenda, sem IA nenhuma. Tem cards novos: o caminho "pelos fundos", a planta do andar de cima e o relógio que "some".
- 61 códigos de trapaça (4K): mesma edição do Hulk. As cenas do exemplo tinham texto na tela toda, então os cards usam a gameplay da própria pessoa + cards animados (setas do código acendendo com a voz, contador de dinheiro, controle PS5/Xbox, cadeado, bêbado, salvar/troféus).

- Eles me deram o GTA 6 (4K): o vídeo de exemplo com o rosto do rapaz trocado pelo da pessoa (troca de rosto + formato do rosto + cabelo), dublado em português com vozes da ElevenLabs e sem a marca do Instagram. Tem uma capa de curiosidade ("ELES ME DERAM ISSO...").
- Bunker secreto (4K, 70 s): mesma edição. O vídeo de exemplo veio por link do TikTok. O card mostra só a faixa nítida da gameplay acima da legenda, sem IA, e ficam de fora os trechos com seta vermelha, "LOCALIZAÇÃO" e "SENHA" do criador. A narração foi gerada pelo Claude na ElevenLabs. Tem cards novos: o checklist "SALVA ESSE VÍDEO", a senha no chão (CLEAVES digitando) e o teclado do cofre acendendo número por número (0072 e 0212). A capa segue a fórmula da capa de curiosidade: "TEM ISSO?!" com seta e círculo no caranguejo.
- Portal secreto pro Vice City (4K, 61 s): o primeiro vídeo feito a partir de uma pesquisa de segredos novos, sem vídeo de exemplo da pessoa. A gameplay vem de streamers no X (o guia do descobridor e um clipe do @Pirat_Nation). O YouTube dá erro 403 para download a partir da nuvem, então não serve. Os créditos da ElevenLabs estavam no fim (840), e a pessoa escolheu a versão curta: 46 s de narração mais a fala do Kent Paul e o card "A ORDEM CERTA", sem narração. Tem cards novos: "AS LETRAS FORMAM" (a frase digitando com a voz) e as 12 peças com letra, tecla e botão do PS2.
- O final do GTA 6 (quadrado, 30 s, só música): no formato do vídeo de exemplo, a pedido da pessoa. Tem recorte sem marcas, câmera lenta, textos contando a história, trilha própria, zoom e clarões nas batidas, e a pergunta no final.
- O advogado da lixeira (4K, 63 s): mesma edição dos outros vídeos, com a estrutura do reel de exemplo (gancho, início, meio e fim). A narração é a voz grátis, porque a ElevenLabs estava sem créditos. O corte muda em cada trecho para fugir do logo, dos títulos e das legendas do criador, e no mapa o pino dele fica coberto pelo nosso.
- Não termine o capítulo 3 (4K, 66 s): mesma edição, com a estrutura do exemplo (@muriloczz): gancho e 3 itens que você perde pra sempre (Halifax, garagem com Porsche, corridas). A narração é a voz grátis. Os trechos borrados das transições do criador foram achados medindo a nitidez de cada quadro.
- Série "Antes do fim do capítulo 3" (4K, um vídeo para cada item do vídeo acima, com o roteiro em `.edicao/roteiros/serie-capitulo3.md`): parte 1, a missão do Halifax (67 s); parte 2, a garagem com a Porsche (65 s); parte 3, a corrida do Yago (61 s). O final de cada parte chama a próxima. A narração é a voz grátis.

## Fluxo aprovado
<proposto em 2026-11-25, aguardando aprovação>

## Skills escritas
- [ ] regras comuns
- [ ] skill mestra

## Próximo passo
Aprovar o plano do fluxo e escolher o nome da skill mestra e o prefixo.
