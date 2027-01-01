# ONE — 46 Funcionários de IA

![ONE — 46 Funcionários de IA](capa-repo-one.webp)

Uma pessoa só, com uma equipe inteira de agentes trabalhando pra vender, fechar, proteger e reter.

## O que tem dentro
46 skills em `skills/`, na ordem do dinheiro: descobrir → oferta → produzir → anunciar → fechar → proteger → reter. Catálogo completo com nome forte e pedido pronto em `VITRINE.md`.

## Onde funciona
- **Muse**: copie as pastas de `skills/` para as custom skills do seu Muse e confirme cada uma pelo nome.
- **Claude Code**: leia `CLAUDE.md` na raiz; skills em `skills/<nome>/SKILL.md`.
- **Cursor**: regras em `.cursor/rules/one.mdc`; skills em `skills/`.
- **Grok / outros bots**: leia `AGENTS.md` na raiz; ele aponta para cada skill.
- **Antigravity / Gravity**: leia `AGENTS.md` e `GEMINI.md`.

## Como usar em 3 passos
1. Instale primeiro o essencial da sua frente (5 skills), não as 46 de uma vez.
2. Confirme cada skill instalada pelo nome.
3. Peça a missão 1 com número: lista, abordados, responderam, reunião, proposta, pago, R$.

## Regras da casa
- Nome forte é marca, não promessa de resultado. O que vale é cliente respondendo, reunião marcada e venda fechada.
- Script que chama serviço externo só roda com aprovação e custo mostrados antes.
- Chave, senha e código nunca em conversa aberta.
- Não inventar número, depoimento, prazo ou escassez.

## Instalar por CLI

Um comando baixa o sistema inteiro:

```bash
git clone https://github.com/dragonproacademy/one.git && cd one
```

Depois instala as 46 skills na ferramenta que tu já usa:

```bash
./install.sh claude      # Claude Code  -> ~/.claude/skills
./install.sh cursor      # Cursor       -> .cursor/rules + skills/
./install.sh codex       # Codex        -> ~/.codex/skills
./install.sh antigravity # Antigravity  -> ~/.gemini/skills
./install.sh opencode    # OpenCode     -> ~/.config/opencode/skills
./install.sh grok        # Grok/bots    -> usa AGENTS.md na raiz
./install.sh all         # tudo de uma vez
```

No Windows (PowerShell):

```powershell
git clone https://github.com/dragonproacademy/one.git; cd one
./install.ps1 claude
```

Sem git? Baixa o ZIP em **Code > Download ZIP**, abre a pasta e roda o mesmo comando.

Atualizar é rodar o mesmo comando de novo: skill que tu editou vai pra
backup datado em `.one-backups/` dentro da pasta de destino antes de ser
substituída — edição tua nunca some. Sem alvo (`./install.sh` sozinho)
nada é instalado. Licença de uso e revenda: ver `LICENSE`.

## Os 46 funcionários

| # | Funcionário | O que faz | Pasta |
|---|---|---|---|
| 1 | **Descubra Se Vende Antes de Gastar** | Ensina a perguntar do jeito certo pra saber se a pessoa quer mesmo comprar, sem cair em elogio vazio. | `mom-test-pro` |
| 2 | **Conheça Seu Comprador de Verdade** | Desenha quem é seu comprador: o que ele sofre, o que ele quer e o que ele já tentou. | `customer-avatar-builder` |
| 3 | **Veja o Que o Concorrente Faz Pra Vender** | Abre o anúncio e a página do concorrente e mostra o truque que ele usa pra vender. | `competitor-ad-intel` |
| 4 | **Copie o Que Já Vende e Faça Melhor** | Pega de 3 a 5 concorrentes que já vendem, compara lado a lado e monta seu caminho até a primeira venda. | `robe` |
| 5 | **O Que Faz o Cliente Dizer Sim** | Mostra as 7 coisas que a cabeça do cliente precisa ver antes de abrir a carteira. | `brain-audit` |
| 6 | **Foco Total no Que Dá Dinheiro** | Corta a distração e aponta a única coisa que merece sua energia hoje. | `cerebro-de-midas` |
| 7 | **Conselho Direto Pra Decidir Sem Travar** | Olha seu momento e dá o conselho reto: o que fazer, o que largar e o próximo passo. | `conselheiro` |
| 8 | **Saia do Travamento e Execute** | Transforma a cabeça travada num plano de uma página, com número e prazo. | `pandora-mindset-engine` |
| 9 | **Conselho dos Maiores Vendedores do Mundo** | Um conselho com 8 mestres de venda e negócio pra opinar na sua oferta, preço e caminho. | `billion-dollar-business-generica` |
| 10 | **Oferta Insana** | Escreve a página, o anúncio e a mensagem que fazem a pessoa querer comprar. | `copy-ofertas-irresistiveis` |
| 11 | **Fábrica de Funcionários Digitais** | Cria um funcionário de IA novo, do zero, pra fazer uma tarefa do seu negócio todo dia. | `fabrica-de-mentes` |
| 12 | **Máquina de Cliente Todo Dia** | Sistema pra negócio local receber cliente todo dia: acha a empresa, mostra onde ela perde cliente, entrega um presente e fecha. | `sistema-cliente-todo-dia` |
| 13 | **A Máquina de E-mails que Vende Milhões** | E-mail frio, assunto, bullet americano e funil de e-mail pra transformar lista com gatilho em conversa e reunião. | `maquina-emails-vende-milhoes` |
| 14 | **Vídeos Que Parecem Cliente Real** | Passo a passo pra criar vídeo estilo cliente de verdade falando do produto, com IA. | `brain-ugc-kit` |
| 15 | **Vídeo Falando Pra Câmera Sem Aparecer** | Cria o vídeo de uma pessoa falando do seu produto, sem você precisar gravar. | `muse-ugc-video` |
| 16 | **Vendedor Virtual Que Não Cansa** | Cria um personagem fixo que apresenta seus produtos em vídeo e foto, sempre com a mesma cara. | `ugc-creator-affiliate` |
| 17 | **Roteiro Curto Que Prende e Vende** | Escreve o roteiro do vídeo curto: os 3 primeiros segundos prendem, o resto vende. | `ugc-scriptwriter` |
| 18 | **Desmonte o Vídeo Que Vendeu Muito** | Abre um vídeo que bombou e mostra, segundo a segundo, por que ele funcionou. | `ugc-teardown` |
| 19 | **Copie o Estilo da Foto Perfeita** | Olha uma foto de referência e escreve a receita pra gerar outra no mesmo estilo. | `ugc-ref-prompt` |
| 20 | **Foto Vira Receita Pra Recriar Igual** | Transforma uma foto que você gostou na receita pronta pra recriar parecida. | `photo-reverse-prompt` |
| 21 | **Edição de Vídeo Que Segura o Dedo** | Monta e corta o vídeo no ritmo certo, com legenda no lugar certo e sem parte morta. | `ugc-montage` |
| 22 | **Vídeo Limpo e Leve Pra Postar** | Deixa o vídeo no tamanho e qualidade certos pra cada rede, sem ficar pesado nem borrado. | `video-pro` |
| 23 | **Página Bonita Sem Cara de Robô** | Limpa a página ou tela tirando o enfeite inútil e deixando só o que ajuda a vender. | `deslop-ui` |
| 24 | **Código Simples Sem Enrolação** | Faz o programa do jeito mais simples que funciona, sem inventar complicação. | `ponytail` |
| 25 | **Anúncios Mega Lucrativos no Instagram e Facebook** | Monta o plano completo do anúncio: pra quem mostrar, quanto gastar e o que o vídeo precisa dizer. | `meta-ads-planner` |
| 26 | **Texto de Anúncio Que Faz Clicar** | Escreve o texto do anúncio em 3 versões fortes, prontas pra testar. | `meta-ads-writer` |
| 27 | **Apareça Quando o Cliente Procura Pra Comprar** | Escreve o anúncio do Google que aparece na hora em que a pessoa já quer comprar. | `google-ads-writer` |
| 28 | **Campanha no Google Montada do Zero** | Monta a estrutura inteira da campanha do Google, pronta pra ligar. | `campaign-architect` |
| 29 | **Descubra o Que o Cliente Digita Pra Comprar** | Lista as palavras que a pessoa digita no Google quando está pronta pra comprar. | `keyword-research` |
| 30 | **Corte o Gasto Inútil do Google** | Olha onde seu dinheiro do Google foi parar e corta o clique que não vira cliente. | `search-terms-miner` |
| 31 | **Raio-X da Conta de Anúncio** | Passa a conta de anúncio inteira no raio-X e lista os consertos na ordem do dinheiro. | `account-audit` |
| 32 | **Saiba Quando Aumentar ou Cortar o Anúncio** | Diz, com número na mesa, onde pôr mais dinheiro e onde cortar. | `budget-scaling-advisor` |
| 33 | **Conte Cada Venda Sem Errar** | Garante que cada venda e cada mensagem sejam contadas uma vez só, sem furo. | `conversion-tracking-setup` |
| 34 | **O Fechador: Conversa Que Vira Contrato** | Estrategista de venda que monta a oferta, quebra a objeção e fecha o contrato. | `doctor-sales-alfred` |
| 35 | **Reunião Hoje, Entrega Amanhã** | Cliente agenda, a reunião é registrada, e a proposta com a primeira entrega sai em até 24 horas. | `reuniao-max` |
| 36 | **Relatório Que o Cliente Entende e Renova** | Transforma número chato em relatório simples que o cliente lê e entende o valor. | `client-report-writer` |
| 37 | **Pague Menos Imposto Dentro da Lei** | Mostra onde sua empresa paga imposto a mais e o caminho legal pra pagar menos e proteger o que é seu. | `anti-leon` |
| 38 | **General da Estratégia Pra Vencer Sem Brigar** | Um conselho de guerra que analisa sua situação e entrega um plano de batalha com prazo. | `napoleon` |
| 39 | **Saia da Dívida e Faça o Dinheiro Trabalhar** | Organiza o dinheiro da casa: corta o vazamento, monta a reserva e faz sobrar pra investir. | `liberdade-financeira` |
| 40 | **Mentor do Dinheiro e da Liberdade** | Mentor financeiro direto: patrimônio, liberdade e cabeça de quem constrói riqueza. | `senhor-x-financial-advisor-v4` |
| 41 | **Cliente Feliz Que Compra de Novo** | Cuida do cliente depois da venda: acompanha o resultado, pede a prova e oferece o próximo passo. | `pos-venda-max` |
| 42 | **Dinheiro Todo Mês Sem Caçar Cliente Novo** | Sistema pra cliente ficar, renovar e gastar mais, em vez de cancelar em silêncio. | `retencao-receita-recorrente` |
| 43 | **Dragon REA Video: A Receita do Vídeo Que Vendeu** | Desmonta o vídeo que bombou cena por cena — filmado, IA ou código — e entrega o plano pra refazer com seu produto. | `dragon-rea-video` |
| 44 | **Dark Pack Viral com IA** | Canal sem aparecer que posta todo dia: objeto falante, stickman, história narrada, ASMR e mascote de marca, com roteiro, prompt e medição. | `dark-pack-viral-ia` |
| 45 | **Máquina de Automação** | Robôs que vendem: WhatsApp com cérebro, lead, atendimento, follow-up, YouTube, LinkedIn e contratação automatizados pra ti e pros teus clientes. | `maquina-de-automacao` |
| 46 | **Dev com Café (beta)** | Página premium sem cara de IA: método em 7 goles, referência Framer/Figma, imagem, motion e prova. | `dev-com-cafe` |

Detalhe completo de cada um, com pedido pronto pra copiar: [VITRINE.md](VITRINE.md).

## Atualização 2026-12-31 — Dark expandido + banco da Máquina

- **Dark Pack Viral com IA** expandido no repo: catálogo expandido + prompts dos 70 formatos divididos em 4 arquivos (01–18, 19–31, 32–50, 51–70), skeleton, novelinha e doraminha.
- **Banco da Máquina de Automação: 167.075 automações.** O arquivo grande fica fora do clone pra baixar rápido. Passo simples: baixa o zip no [Release do banco](https://github.com/dragonproacademy/one/releases/tag/maquina-automacao-banco-v1), extrai e substitui a pasta `skills/maquina-de-automacao` pela do zip. Aí a busca local funciona: `python3 skills/maquina-de-automacao/scripts/buscar_automacao.py whatsapp lead`.

## Atualização 2026-12-30 — ONE ganha a Máquina de Automação

- **Máquina de Automação** (`maquina-de-automacao`): robôs que vendem. WhatsApp com cérebro primeiro, lead, atendimento, follow-up, YouTube, LinkedIn, contratação e financeiro automatizados pra ti e pros teus clientes, com kit completo de instalação, hospedagem, estratégia e funil.

## Atualização 2026-12-29 — V2

- **Dragon REA Video** (`dragon-rea-video`): desmonta o vídeo que vendeu cena por cena — filmado, IA ou código — legenda, áudio e ritmo, e entrega o plano pra refazer com teu produto, sem copiar o vídeo dos outros.
- **Dark Pack Viral com IA** (`dark-pack-viral-ia`): canal sem aparecer que posta todo dia. Catálogo completo de formatos dark, biblioteca de prompts completos de 70 formatos no padrão v2 (personagem travado, uma ação por clipe, gancho em 3 segundos, capa de 3 palavras), objeto falante, skeleton, stickman, história narrada, ASMR e mascote de marca. Constância vira audiência, audiência vira Pix — medindo 48h, sem promessa de ganho.
- **UGC Creator Affiliate** ganhou a referência REA: desmontar a referência cena por cena antes de refazer.

## Atualização 2026-12-28

- **UGC Creator Affiliate atualizada**: remake de formato viral com Popost (link vira projeto editável), pacote de consistência fechado (foto + board JSON + corpo inteiro + expressões + casa), roupa/fundo rotacionando pra parecer pessoa real, voz travada sincronizada e capa em todo vídeo. Detalhe em `skills/ugc-creator-affiliate/references/popost-remake.md`.
- **Oferta Insana v1.3.1**: 82 armas de funil mineradas de Swipefile/Swiped, com a biblioteca completa em `skills/copy-ofertas-irresistiveis/references/swipe-funis.md` e referências por tema.

## Atualização 2027-01-01 — Skill 46 beta: Dev com Café
Dev com Café entra em beta como skill 46: método Café em 7 Goles, referências Framer/Figma auditadas, página premium com imagem, motion e prova em navegador real. Instale pelo nome `dev-com-cafe`, teste numa página real e traga a prova.
