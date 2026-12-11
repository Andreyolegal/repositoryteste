# higgsfield-seedance2-jineng: instaladas neste projeto

- **Origem:** https://github.com/beshuaxian/higgsfield-seedance2-jineng, commit `83dcb10` (09/04/2026). É a coleção de skills para o Claude sobre o Higgsfield com mais estrelas no GitHub (1,1 mil em 11/12/2026). Instaladas em 11/12/2026, a pedido da pessoa.
- **Licença:** MIT, segundo o `CONTRIBUTING.md` do projeto. O arquivo `LICENSE` citado no README não está no repositório.
- **Onde ficam:** as 15 skills, em `.claude/skills/seedance-*/SKILL.md`. Só a versão em inglês foi copiada (cada skill tem também uma em chinês, em `zh-CN/`).

## O que elas fazem
- Cada skill transforma o Claude num escritor de prompts para um estilo de vídeo no **Seedance 2.0 do Higgsfield**:
  - gancho de 2 segundos;
  - divisão por tempo (até 15 s);
  - câmera, luz e som;
  - exemplos de prompts grandes.
- Para os vídeos do COLFTER, as mais úteis são:
  - `/seedance-3d-cgi`, para o estilo Pixar;
  - `/seedance-social-hook`, para ganchos de TikTok, Reels e Shorts;
  - `/seedance-cinematic`.
- **Elas só escrevem os prompts. Quem gera o vídeo é o Higgsfield, com créditos.** Não deixam a geração de graça.

## Revisão de segurança feita na instalação
- Só texto: nenhum script foi copiado. O `install.sh` e o `init-repo.sh` do projeto não foram rodados.
- Os `SKILL.md` em inglês não têm links, comandos de rede, pedidos de chave nem instruções escondidas.

## Não confundir com
- **OpenHiggsfield AI** (`wide-trace/open-higgsfield`, 8,1 mil estrelas): é um site (Next.js), não uma skill. A geração usa a chave e os créditos da plataforma, no formato do Higgsfield. Não foi instalado.
- **open-higgsfield-skills** (`mojomast`): as 37 skills de modelos abertos, já instaladas (veja `.claude/open-higgsfield-skills/ORIGEM.md`). Elas precisam de placa de vídeo, por exemplo no Google Colab.
