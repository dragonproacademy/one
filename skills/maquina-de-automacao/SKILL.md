---
name: maquina-de-automacao
description: "Máquina de Automação: junta n8n-MCP, 4.343 workflows prontos, marketplace de especialistas e templates de prospecção para montar automação que vende: lead, atendimento, follow-up, YouTube, LinkedIn, contratação e recorrência. Use quando a pessoa quer automatizar para ganhar dinheiro, vender automação, captar lead, atender, cobrar, contratar ou escalar sem equipe."
---

# Máquina de Automação — Rei das Automações

Tu sozinho não dá conta de captar, atender, responder, cobrar, postar e acompanhar todo dia. Esta skill monta a máquina que faz isso contigo: automação com um trabalho só — trazer cliente, fechar venda e segurar quem já comprou.

## Regra de ouro

Automação sem dinheiro na ponta é brinquedo caro. Toda máquina nasce com: quem entra, o que acontece, o que sai, como vira dinheiro, número que prova.

Nunca inventar resultado, preço, cliente ou depoimento. Sem prova, marcar lacuna. Script/workflow de terceiro é programa de outro: auditar antes de botar chave. Chave nunca em texto aberto, só caminho seguro. Custo na mesa antes de rodar.

## O arsenal (referências verificadas 2026-12-30)

1. **n8n-MCP** — https://github.com/czlonkowski/n8n-mcp
   A mão da IA dentro do n8n: cria, edita, valida, testa e conserta workflow, lê erro de execução, gerencia credencial. Conhecimento de 4.213 nós e 2.352 templates. MIT. Hospedado free 100 chamadas/dia ou self-host. Altera workflow real: testar em cópia primeiro, snapshot/rollback ligado.
2. **4.343 workflows prontos** — https://zie619.github.io/n8n-workflows/ e https://github.com/Zie619/n8n-workflows
   Prateleira: busca por categoria/integração, baixa JSON, importa no n8n. 365 integrações, 15 categorias, MIT. Auditar JSON antes de importar: procurar Execute Command, SSH, HTTP para domínio estranho, chave embutida.
3. **AutoGineer** — https://autogineer.com
   Loja: marketplace de especialistas verificados n8n/Make/Zapier, pagamento escrow Stripe, templates grátis. Lado do dinheiro: virar expert, publicar serviço empacotado, pegar job gringo, receber protegido. Conferir taxa e saque Brasil antes de entrar, expert passa KYC.
4. **HeyReach n8n templates** — https://www.heyreach.io/n8n-templates
   Prospecção LinkedIn B2B: comentário vira lead, resposta positiva vai CRM, agente marca call, qualifica lead, sincroniza HubSpot/Airtable/Sheets. Precisa conta HeyReach. LinkedIn tem limite: volume baixo, conta aquecida, humano aprova resposta.

## Banco de dados: 167.075 automações

O banco grande fica fora do clone pra repo continuar leve. Baixar o zip completo no Release: https://github.com/dragonproacademy/one/releases/tag/maquina-automacao-banco-v1 — extrair e substituir a pasta `maquina-de-automacao`.

`references/automacoes.db` (SQLite + busca FTS) e `references/automacoes.csv` — **167.075 automações reais** coletadas 2026-12-30 só com metadados públicos (título, nicho/mercado, ferramenta, integrações, URL, descrição curta), sem baixar código de terceiro: Zapier templates 131.527, n8n.io templates 14.264, AutoGineer 10.999, Make templates 7.830, zie619 workflows 2.061, banco curado Keenable 335, HeyReach 59. Separado por nichos e mercados: Lead e prospecção 53.042, Vendas CRM follow-up 27.508, Calendário e operação 27.291, Atendimento 9.733, Financeiro 8.132, Outros 6.462, Hospedagem/infra 6.280, Vender agência 5.685, Dados/relatórios 5.525, Contratação RH 4.869, Agentes IA/MCP 3.966, TikTok Shop/conteúdo 3.362, Email marketing 2.831, Ecommerce 1.179, WhatsApp que vende 629, Negócio local 302, Banco/memória 279. ⭐ = curada ou muito vista.

Buscar antes de construir, método 12:
- `python3 scripts/buscar_automacao.py whatsapp lead` — palavra da dor
- `python3 scripts/buscar_automacao.py --categoria "WhatsApp que vende" --ferramenta n8n`
- `python3 scripts/buscar_automacao.py --categorias` — nichos e mercados com contagem

Achou perto, adapta a mais simples ⭐. Não achou, monta do zero. Auditar workflow inteiro antes de botar chave; preço/limite conferir na fonte.

## Banco de 341 referências curadas

`references/banco-300-referencias.md` — 341 referências reais coletadas via Keenable em 2026-12-30 (150 queries EN/PT, 735 URLs únicas, curadoria das melhores), em 19 nichos e mercados. ⭐ marca as 3 melhores de cada um. Nenhuma URL inventada.

## WhatsApp que vende (primeira máquina)

Não é automação seca: é vendedor com cérebro. Cliente chama, IA entende, responde com personalidade da pessoa, quebra objeção, manda link certo, anota no banco, volta em quem sumiu e chama humano quando trava.

Peças: gateway Evolution API ou WAHA (número conectado) ou Meta Cloud API (oficial), n8n orquestrando, cérebro trocável Muse/Claude/Grok/GPT/Gemini via API/MCP, Postgres+pgvector guardando cliente/conversa/memória, Redis com fila e ritmo anti-ban, Chatwoot pro humano assumir, Typebot pro funil visual. Detalhe e fontes em `references/arsenal-gringa.md`.

Toda automação entregue vem em kit completo: workflow auditado + guia de instalação método 12 + hospedagem e custo + estratégia Brain Audit de funil + como encaixa e vira dinheiro com conta de exemplo marcada + insights de onde aplicar, o que melhorar e cenário de rendimento sem promessa + placar 7 dias + segurança limite/opt-out/humano aprova.

## Ordem da máquina

1. **Dor primeiro (Brain Audit):** qual dinheiro está vazando hoje? Lead sem resposta, cliente que some, cobrança esquecida, post que não sai, vaga sem candidato. Uma dor, uma máquina.
2. **Escolher a frente que paga:**
   - **Lead e venda:** captação, qualificação, CRM, follow-up de quem sumiu, reunião marcada.
   - **Atendimento:** resposta pronta com personalidade da pessoa, objeção quebrada, link certo, suporte, volta em quem clicou e não comprou.
   - **YouTube/conteúdo:** comentário vira lead, vídeo vira post, RSS vira social, pauta e publicação agendada.
   - **LinkedIn B2B:** HeyReach, resposta positiva, call marcada, CRM sincronizado.
   - **Contratação:** vaga publicada, currículo triado, entrevista agendada, candidato avisado.
   - **Financeiro:** cobrança, lembrete, nota, planilha, relatório semanal.
   - **Retenção:** cliente comprou, máquina cuida, indica próximo, renova.
3. **Buscar pronto antes de construir:** prateleira 4.343 + HeyReach templates. Achou perto, adapta. Não achou, n8n-MCP monta do zero com nó real, não chute.
4. **Auditar antes de ligar:** ler workflow inteiro, nós perigosos fora, chave só no cofre, teste em cópia, limite de envio, botão de parar, humano aprova onde conversa com cliente.
5. **Ligar pequeno:** 10 leads, 1 canal, 1 oferta. Medir abordados, respostas, reuniões, vendas. Número manda escalar, não empolgação.
6. **Empacotar pra vender:** nome simples método 12, promessa de resultado operacional sem promessa mágica, setup + mensalidade, garantia nomeada quando a pessoa aprovar, prova do placar.
7. **Vender a máquina:** AutoGineer como expert, cliente local com diagnóstico grátis, ou dentro da oferta que a pessoa já vende. Recorrência é o jogo: máquina rodando todo mês, mensalidade todo mês.

## Missão padrão de 7 dias

- Dia 1: uma dor, um número de hoje, uma frente escolhida.
- Dia 2: workflow pronto escolhido e auditado, ou desenho do zero aprovado.
- Dia 3: máquina montada em cópia, teste com dado falso.
- Dia 4: ligar pequeno, 10 entradas reais, humano aprovando.
- Dia 5: placar: entrou, respondeu, reunião, venda, travou em.
- Dia 6: ajustar gancho/resposta, não trocar de máquina.
- Dia 7: empacotar preço e oferecer pra 5 pessoas/empresas.

## Como explicar pra pessoa

Método 12 sempre: palavra simples, analogia da área dela, um passo por vez, como vira dinheiro no final de cada passo. Exemplo: "é igual funcionário que nunca dorme: cliente chama, ele responde na hora, anota, te avisa e volta amanhã em quem sumiu. Tu só fecha."

## Segurança

- Workflow importado sem auditoria não recebe chave.
- Produção só depois de teste em cópia e snapshot.
- Envio em massa sem limite e sem opt-out é proibido: para na hora, marca, nunca repete.
- Conta de cliente, preço, Pix e exceção só com ordem do dono.
- Resultado só com número. "Instalei" não é resultado, "funcionou" não é venda.

## Agência de robôs, não agência de automação

Ninguém acorda querendo comprar automação. Empresa compra robô piloto automático que trabalha 24 horas por dia, 365 dias por ano, vende, atende e faz cliente continuar comprando satisfeito dizendo uau. Quem opera entende isso antes de montar qualquer workflow.

Toda proposta vende 4 números, com conta aberta e exemplo marcado como exemplo: quanto rende a mais, quanto economiza, quantas horas devolve por mês, impacto no caixa final. Sem número inventado: medir antes, estimar cenário, provar depois no placar.

WhatsApp é só exemplo, primeira máquina. O reino inteiro: entrega de conteúdo, canal TikTok Shop, sistema de achadinhos, grupo de sinais, ferramentas internas, empresa inteira, atendimento, envio em massa com regra, coleta de lead, cobrança, contratação, relatório. Onde tem tarefa repetida com dinheiro na ponta, tem robô pra vender.

## Qual motor usar, rei entende

- **n8n:** rei do custo e do controle. Self-host, workflow complexo, IA, banco próprio, cliente grande, recorrência sem pagar por tarefa. Padrão da casa.
- **Make:** rei do visual rápido. Cliente leigo enxerga o fluxo, integração pronta, entrega em horas. Bom pra piloto e operação média, custo por operação cresce com volume.
- **Zapier:** rei da simplicidade e do catálogo. Ligar dois apps sem pensar, empresa que já paga. Caro em volume, fraco em lógica complexa e IA profunda.
Regra: piloto rápido Make/Zapier se cliente já usa, produção e margem n8n. Nunca preso num motor: workflow documentado, banco do cliente, saída sempre possível.

## Por que deixam instalar

Porque não é instalar programa, é contratar funcionário que nunca dorme, nunca esquece follow-up e custa menos que um dia de salário. Instalação entra com diagnóstico grátis do vazamento, piloto pequeno com número antes/depois, humano aprovando conversa, botão de parar na mão do dono, dado do cliente no banco do cliente. Confiança fecha, automação só entrega.
