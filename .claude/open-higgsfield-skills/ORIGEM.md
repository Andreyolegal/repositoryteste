# open-higgsfield-skills: instaladas neste projeto

- **Origem:** https://github.com/mojomast/open-higgsfield-skills, commit `5a1a2d4` (30/10/2026). Instaladas em 04/12/2026.
- **Licença:** MIT (veja `LICENSE`). Os arquivos de terceiros mantêm as licenças próprias (`NOTICE`, `THIRD_PARTY_LICENSES.md` e a pasta `licenses/`).
- **Onde ficam:**
  - as 37 skills: em `.claude/skills/`, uma pasta por skill, cada uma com o seu `SKILL.md`;
  - este arquivo e as licenças: em `.claude/open-higgsfield-skills/`.

## O que elas precisam para gerar imagem e vídeo
- Um servidor **ComfyUI com placa de vídeo (GPU)**. A memória da placa define o nível:
  - **draft:** 16 GB;
  - **standard:** 24 GB;
  - **max:** 40 GB.
- O ambiente na nuvem do Claude Code **não tem GPU**.
- **No Google Colab:**
  - a T4 grátis (16 GB) só chega no nível draft, e o próprio pacote avisa que o vídeo LTX pode faltar memória nela;
  - o alvo realista, segundo o README, é a L4 ou a A100, que são pagas.
- **Sem GPU, funcionam:** shot-planning, story-bible, continuity-check, shot-qc, film-assembly e subtitles-captions (a parte feita com ffmpeg).

## Licença dos modelos (importante para vídeo monetizado)
- **LTX-2:** Lightricks LTX-2 Community License. Não é open source, e tem condições de uso e de faturamento.
- **FLUX.2 Klein 9B:** não comercial.
- **insightface buffalo_l** (usado em character-swap-h3): não comercial.
- **Stable Audio Open:** Stability AI Community License.
- Antes de usar qualquer modelo num vídeo que dá dinheiro, confira o model card dele.

## Situação do projeto (segundo o próprio README)
- É um projeto novo, feito pela comunidade.
- A maioria dos workflows nunca rodou numa GPU.
- O runner do Colab só foi testado com um servidor simulado.

## Revisão de segurança feita na instalação
- **Arquivos:** nenhum binário e nenhum link simbólico.
- **Scripts:** usam só a biblioteca padrão do Python.
- **Conexões:** vão só para:
  - o servidor ComfyUI que você indicar;
  - o servidor local de visão (usado pela skill still-qa);
  - o Hugging Face, para baixar os modelos no Colab com o seu próprio token.
- **Scripts não executados:** os scripts do pacote não foram rodados neste ambiente. O sistema de permissões bloqueou, e aqui também não há servidor ComfyUI.

## Como atualizar
Baixe o repositório de novo e copie as pastas de `skills/` para `.claude/skills/`, substituindo as antigas.
