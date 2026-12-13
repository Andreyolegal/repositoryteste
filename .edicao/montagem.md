# Montagem do fluxo de edição

Fase atual: 6 (teste do fluxo num vídeo de verdade) · Atualizado em 2026-12-09

**Para editar um vídeo: digite `/editar`** (com o link do vídeo de exemplo, ou sozinho para ver onde cada vídeo parou).

## Ambiente
- Sistema: Linux (sessão na nuvem, temporária) · Python: 3.13 · FFmpeg: 6.1 · Node.js: 22 · Git: 2.43 · GPU: não
- Instalado nesta montagem: Piper (voz grátis pt-BR), faster-whisper (transcrição local), OpenCV, onnxruntime + LaMa (remoção de legenda queimada), fonte Anton
- Rede liberada no ambiente `repositoryteste`: Higgsfield (download/upload), Hugging Face (modelos), TikTok (baixar o vídeo de exemplo pelo link, com yt-dlp), ElevenLabs (baixar a narração gerada)
- TikTok (12/12/2026): só o servidor de vídeo `v16-webapp-prime` está liberado. Os formatos do yt-dlp que terminam em `-0` vêm dele: baixar com `-f "best[format_id$=-0][vcodec^=h264]/best[format_id$=-0]/download"`. Sem isso, o yt-dlp tenta o `v19` e dá erro 403.

## Decisões (confirmadas na prática, em 4 vídeos)
- Revisão: **vídeo pronto (MP4)**, ajustes pelo chat
- Tipo e formato: Reels/TikTok/Shorts de curiosidades, dicas e easter eggs de GTA 6, vertical 9:16, 30 fps, **mais de 60 s** (regra do Creator Rewards)
- Pastas: ferramentas `.edicao/` neste repositório; roteiros em `.edicao/roteiros/`; marca em `marca/`. Desde 08/12/2026 também há:
  - `.edicao/scripts/`: scripts testados, com o motor cidade neon e um índice no README;
  - `.edicao/perfis/cidade-neon/`: o perfil;
  - `.edicao/videos/<slug>/`: o estado de cada vídeo;
  - `.edicao/aprendizados.md`: o caderno de aprendizados;
  - `.edicao/fontes/`: a fonte Anton.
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
- Nomes: **sem prefixo** (o comando é o próprio nome da etapa, como `/engenhariareversa`); a skill mestra é **/editar** (definido em 08/12/2026)
- Imagens de IA (só quando o vídeo pede): `/flux3-klein-stills` (grátis, precisa de ComfyUI com placa de vídeo, como o Colab) ou o Higgsfield (pago), sempre com o custo aprovado antes

## Perfil
- **cidade-neon**, em `.edicao/perfis/cidade-neon/`. Os arquivos foram separados em 08/12/2026 a partir do que estava aqui, com os números do motor:
  - `identidade.md`: cores, fontes, material, marca e o que nunca usar;
  - `estilo-motion.md`: velocidades, câmera da cidade, legenda e cards;
  - `estilo-som.md`: voz, trilha, efeitos e níveis;
  - `estilo-roteiro.md`: a estrutura da referência 01, a duração, o gancho, o CTA, os fatos e a escrita para a voz;
  - `estilo-entrega.md`: a capa de curiosidade e o formato das descrições;
  - `catalogo.md`: os cards que já funcionaram.
- **Falta:** medir as curvas das referências com números (hoje só existem os números do motor). Isso pode ser feito quando a pessoa quiser revisar o estilo.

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

## Em andamento
- **manobrista** (12/12): animação estilo Pixar por IA, a partir de um reel do @HelloTinyOllie (o bebê que dá bronca no pai pelo telefone, 31 s). A história pedida: um jovem trocado pela namorada volta rico numa Lamborghini, e o namorado dela é o manobrista. A ficha foi aprovada e o roteiro ("A moeda do busão", ~68 s, com uma versão curta de ~30 s) aguarda aprovação. O protagonista é o avatar da pessoa e se chama **Zion** (nome dado por ela em 13/12; antes eu tinha usado "Colfter"). A imagem de referência dos personagens é a cena do término que ela mandou. A geração ainda depende de créditos no Higgsfield (saldo 0,25) ou do Colab.
  - **Cena do término (13/12):** a pessoa mandou uma imagem Pixar do término e pediu para animar aqui, sem Higgsfield. A prévia (26 s, 1080x1920, sem som) foi feita em 2.5D com os scripts de `.edicao/scripts/anima/`: balões tirados com o LaMa, imagem ampliada 4x, paralaxe, soluço, lágrimas, moeda e balões no estilo da imagem. O roteiro de voz está em `.edicao/roteiros/manobrista-cena-termino-voz.md` e aguarda aprovação. Sem GPU não há movimento de boca de verdade nem animação gerada por IA: para isso, o caminho grátis é o Colab.
- **relogio_original** (13/12): a pessoa mandou um reel Pixar do @astrobalo (22,9 s: dois rapazes testam numa joalheria qual relógio é original, e o do ricaço é réplica; é anúncio da marca sacou.ai e fecha com o criador real) e pediu um vídeo parecido, feito aqui, sem Higgsfield. Projeto criado; a `/engenhariareversa` está pendente. Para fazer aqui falta a fonte das imagens Pixar: nesta máquina não há GPU para gerar imagens com qualidade. A pessoa pode gerar cada imagem de graça (no Bing ou no ChatGPT) a partir dos prompts que escrevo e mandar para cá, ou usar o Colab grátis. Não copiar a marca, os personagens nem o fechamento com o criador.
- **cabana_secreta** (12/12): vídeo de curiosidade feito a partir de uma pesquisa de temas novos, com a gameplay de um guia do TikTok (@mislead). O tema é a cabana secreta do lago Tallaloko: as estações da BURG (cofre 80085), o e-mail da Poppers, o código 7304, a faca Tallaloko e cerca de 67 mil em joias. A ficha (`.edicao/videos/cabana_secreta/ficha.md`) aguarda aprovação. Ela traz também outros temas novos para os próximos vídeos (pistas de Liberty City, a mensagem da rádio, Tenebrae Lux).
- **Teste do Chatterbox** (11/12, a skill `/voiceover`, voz grátis e aberta, que copia uma voz a partir de uma gravação curta): por enquanto **só teste**, sem mudar a `/narracao` nem a `/engenhariareversa`. A ideia é que a voz fixa do canal seja **a da própria pessoa**: ela grava de 10 a 15 s e o Chatterbox copia. O teste roda num ambiente separado (PyTorch + Chatterbox, cerca de 9 GB na pasta temporária, sem mexer no que já funciona). Depois do teste da cópia da voz, a pessoa decide se ele entra no fluxo.
  - Resultado do teste (11/12): a cópia ficou 0,91 a 0,95 parecida com a gravação, e o Whisper entendeu todas as palavras. Na CPU, gera 1 s de voz em 6 a 7 s.
  - Para instalar de novo: o ambiente usa Python 3.12, `chatterbox-tts==0.1.7` e `setuptools<81`. Sem esse `setuptools`, a marca d'água não carrega. O modelo baixa com `HF_HUB_DISABLE_XET=1`, porque o servidor Xet do Hugging Face não está liberado na rede.
- **humilde_exibido** (11/12): animação estilo Pixar por IA, a partir do vídeo do @xs.gabriel_ (o humilde e o exibido). A ficha está pronta, e o roteiro ("O entregador e o hipercarro") aguarda aprovação. A narração ficou pronta (71 s, Chatterbox, `voz/dialogo.py` e `voz/fecha_dialogo.py`) e também aguarda aprovação. **A pessoa pediu a voz dela no vídeo:** o entregador e a narração usam a cópia da voz dela no Chatterbox, e o exibido usa a voz padrão do Chatterbox. As cenas dependem de créditos no Higgsfield (saldo 0,25) ou de uma GPU no Colab (open-higgsfield-skills).
- **entregador_10s** (11/12): versão de 10 s do humilde_exibido, para testar o Higgsfield gastando no máximo 35 créditos. O roteiro aguarda aprovação. É um plano só, no Wan 2.7, com a boca sincronizada às vozes: 19 créditos, ou 34 com uma segunda tentativa.
- **panela_pressao** (primeiro vídeo pelo `/editar`, 09/12): a `/engenhariareversa` está pronta e aguarda aprovação (ficha em `.edicao/videos/panela_pressao/ficha.md`). O exemplo é uma música infantil animada do canal Animadinhos, não gameplay, então a animação não pode ser aproveitada. Antes do `/roteiro`, a pessoa decide a imagem (animação nossa no código ou IA), a voz cantada e um perfil infantil.
- O garoto que vazou o GTA 6 (vídeo animado por IA, estilo Pixar): o roteiro, a narração (voz grátis, 73,5 s), os tempos e o plano de cenas com os prompts estão prontos em `.edicao/roteiros/hacker-gta6*`. Falta gerar as cenas no Higgsfield, que espera os créditos (a pessoa avisa com "comprei").

## Fluxo aprovado (08/12/2026)
1. `/editar` (mestra): começa um vídeo novo ou mostra onde o vídeo parou e abre a etapa certa.
2. `/engenhariareversa`: baixa e destrincha o vídeo de exemplo (cortes, área nítida, legendas queimadas, estrutura e fatos) e entrega a ficha. Sem exemplo, faz a pesquisa.
3. `/roteiro`: texto novo a partir da ficha, com os fatos conferidos e as fontes, e a versão para a voz.
4. `/narracao`: ElevenLabs ou Piper, com teste de pronúncia e o tempo de cada palavra alinhado ao roteiro.
5. `/imagens` (só quando precisa): imagens de IA pelo `/flux3-klein-stills` ou pelo Higgsfield, com o custo aprovado.
6. `/cenas`: a gameplay limpa (área nítida, sem legenda antiga, sem piscar outro corte) ou as cenas animadas.
7. `/montar`: o mapa dos cards, depois o render cidade neon em 1080 para revisar e em 4K depois de aprovado.
8. `/som`: trilha própria, efeitos, ducking e −14 LUFS no vídeo final.
9. `/entrega`: conferência final, capa, descrições, comentário para fixar, respostas, commit e envio.

Valem para todas: as regras comuns (`.claude/skills/editar/regras-comuns.md`).

## Skills escritas (em `.claude/skills/` deste repositório, para durarem entre sessões)
- [x] regras comuns (`editar/regras-comuns.md`)
- [x] skill mestra `/editar`
- [x] `/engenhariareversa`
- [x] `/roteiro`
- [x] `/narracao`
- [x] `/imagens`
- [x] `/cenas`
- [x] `/montar`
- [x] `/som`
- [x] `/entrega`
- [x] scripts testados guardados em `.edicao/scripts/` (o motor passou no teste de regressão: quadros idênticos aos do vídeo da corrida do Yago)

## Próximo passo
Fase 6: rodar o fluxo inteiro pela `/editar` num vídeo de verdade (o próximo vídeo de gameplay, ou o do hacker quando os créditos chegarem). É nesse teste que nascem os scripts que faltam. Já existem o `estado.py` e os de `reversa/` (09/12, testados no vídeo da panela). Faltam a conferência das cenas e a conferência final. Os aprendizados do teste entram nas skills.
