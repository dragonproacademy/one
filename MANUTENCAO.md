# Manutenção — cópias de propósito

Skill instalada sozinha precisa funcionar. Por isso algumas coisas são
copiadas de propósito, e a regra é: **mudou numa cópia, muda em todas na
mesma entrega** — `tools/validar_repo.py` (CI) confere o que dá pra conferir.

- **AGENTS.md = CLAUDE.md = GEMINI.md** (raiz): cada ferramenta lê o seu
  arquivo. Edite um e copie pros outros dois. O validador falha se divergirem.
- **Referências AdSkills** (`references/adskills-output-voice.md`,
  `connected-account-safety.md` e irmãs) repetidas nas skills de anúncio:
  a skill de anúncio funciona sem as outras instaladas. O validador falha
  se as cópias de um mesmo nome divergirem.
- **Scripts UGC duplicados** entre `ugc-creator-affiliate` e
  `muse-ugc-video` (`common.py`, `gen_image.py`, `gen_video.py`): cada
  skill roda sozinha e os textos estão em idiomas diferentes (pt-BR e
  chinês). Correção de segurança/custo entra nas duas na mesma entrega.
- **Capas**: uma por uso, webp. `capa-repo-one.webp` é a do README;
  `skills/maquina-emails-vende-milhoes/capa-quadrada.webp` é a da skill.
  `index.html` é página única com imagem embutida de propósito (abre
  sozinha, sem arquivo vizinho).

- **Banco da Máquina** (`automacoes.db`/`.csv`, 167.075): fora do git
  (`.gitignore`), vai no Release `maquina-automacao-banco-v1`. Nunca
  commitar o banco no clone; atualizou o banco, sobe Release novo e
  troca o link na skill/README/AGENTS na mesma entrega.

Antes de subir qualquer atualização: `python3 tools/validar_repo.py`.
