# Matriz de cobertura — nada de fora

Use este arquivo para auditar a skill: cada pilar, cada autoridade e cada competência tem um lugar explícito. Se algo não estiver aqui, está faltando.

## 1. Os pilares × onde estão

| # | Pilar | Onde está | Estado |
|---|---|---|---|
| 1 | Metadados, identidade e gatilhos | `SKILL.md` frontmatter, §0, §1 | completo |
| 2 | Objetivo North Star | `SKILL.md` §2 (NRR/GRR + árvore) | completo |
| 3 | Base de conhecimento estruturada | `SKILL.md` §3 + `references/01` a `20` | completo |
| 4 | Árvore de decisão e heurísticas | `SKILL.md` §4 (ticket, sintoma, RFM, risco, toque) | completo |
| 5 | SOP passo a passo | `SKILL.md` §5 (8 passos com saída verificável) | completo |
| 6 | Tom de voz | `SKILL.md` §6 | completo |
| 7 | Guardrails | `SKILL.md` §7 (13 proibições) | completo |
| 8 | Casos extremos | `SKILL.md` §8 (10 cenários) | completo |
| 9 | Templates de saída | `SKILL.md` §9 (7 templates) | completo |
| 10 | Exemplos gold | `SKILL.md` §10 (4 exemplos) | completo |
| 11 | Camada de oferta e aquisição (v1.1) | `SKILL.md` §0, §1, §4.0 + `12`–`19` | completo |
| 12 | Execução e ritmo (EOS) | `20-tracao-eos.md` | completo |

## 2. As obras × capítulos cobertos

### 2.1 Retenção (v1.0)

| Obra | Blocos da obra | Arquivo | Cobertura |
|---|---|---|---|
| *Customer Success* (Mehta, Steinman, Murphy) | Parte I (economia do cliente, 10 leis), Parte II (segmentação, high-touch/tech-touch, onboarding, renovação), Parte III (tecnologia, CCO, métricas) | `01-customer-success.md` | 10 leis + operação + métricas + erros |
| *Never Lose a Customer Again* (Coleman) | 8 fases, 6 canais, preframing, Investigate/Observe/Personalize/Surprise, medição, 100 dias | `02-nunca-perca-joey-coleman.md` | 8 fases com objetivo/erro, canais, método, ferramentas, métricas |
| *Receita Previsível* (Ross/Tyler) | Sales 2.0, 4 papéis, Cold Calling 2.0, 3 metas do dia, 3 tipos de lead, handoff, vender para o sucesso | `03-receita-previsivel.md` | todos os blocos + métricas por papel |
| *Obviamente Incrível* (Dunford) | posicionamento como contexto, 5(+1) componentes, 10 passos, canvas, uso em CS | `04-obviamente-incrivel.md` | componentes, passos, canvas, churn |
| *The Mom Test* (Fitzpatrick) | 3 regras, 3 dados ruins, 5 defesas, escopo, compromisso/avanço, segmentação | `05-the-mom-test.md` | regras, tabela de perguntas, moedas, processo |

### 2.2 Oferta, persuasão e venda (v1.1)

| Obra | Blocos | Arquivo | Cobertura |
|---|---|---|---|
| *The Brain Audit* (D'Souza) | 7 perguntas, auditoria de peça | `12-the-brain-audit.md` | 7 perguntas, regras IF/THEN, auditoria, uso por ticket |
| *Cashvertising* (Whitman) | LF8, 9 desejos, 17 leis, 41 técnicas, checklist 46 pontos | `13-cashvertising.md` | LF8, leis, 12 técnicas, checklist reduzido |
| *$100M Offers* (Hormozi) | mercado, equação de valor, trim & stack, garantias, preço, nome | `14-oferta-hormozi.md` | 4 traços de mercado, fórmula, 4 garantias, MAGIC |
| *DotCom Secrets* / *Expert Secrets* (Brunson) | escada, tripwire, hook-story-offer, crenças, Perfect Webinar | `15-funis-e-escada-de-valor.md` | escada, funis, 3 crenças, webinário |
| *SPIN Selling* (Rackham) | 4 etapas, implícito/explícito, FAB, avanço | `16-spin-e-gap-selling.md` | etapas, perguntas, regras de avanço |
| *Gap Selling* (Keenan) | estado atual/futuro, gap, pipeline | `16-spin-e-gap-selling.md` | definição, tabela de descoberta, erros |
| *Never Split the Difference* (Voss) | espelho, rótulo, "não", calibradas, Ackerman, Black Swans | `17-negociacao-voss.md` | 7 ferramentas, 6 passos do Ackerman |
| *Prospecção Fanática* / *Sales EQ* (Blount) | 30 dias, substituição, 5 objetivos, IE | `18-prospeccao-e-inteligencia-emocional.md` | regra, lei, objetivos, 4 inteligências |
| *Tração* (Wickman) | 6 componentes, VTO, rocks, scorecard, L10, IDS | `20-tracao-eos.md` | 8 perguntas, 1–7 rocks, agenda de 90 min |

## 3. Autoridades × onde aparecem

| Autoridade | Onde governa | Arquivo |
|---|---|---|
| Lincoln Murphy | Definição de sucesso, valor realizado, segmentação | `01`, `10` |
| Nick Mehta | 10 leis, categoria, CCO, receita recorrente | `01`, `10` |
| Joey Coleman | 100 dias, 8 fases, canais | `02`, `10` |
| Fred Reichheld | NPS, lealdade, lucro bom | `06`, `10` |
| Shep Hyken | Atendimento, cultura, consistência | `10` (+ `SKILL.md` §6) |
| Dan Steinman | Operação, playbooks, cadência, CSM | `01`, `10` |
| Guy Nirpaz | Cultivar base, customer-led growth | `10` (+ `SKILL.md` §2) |
| Alex Hormozi | Oferta, valor, preço, garantia | `14`, `19` |
| Russell Brunson | Escada, funil, crença | `15`, `19` |
| Neil Rackham | Discovery, avanço | `16` |
| Keenan | Gap, qualificação por problema | `16` |
| Chris Voss | Negociação de condições | `17` |
| Jeb Blount | Prospecção, IE, matemática de funil | `18` |
| Drew Eric Whitman | Atenção e copy | `13` |
| Sean D'Souza | Diagnóstico da peça | `12` |
| Gino Wickman | Execução e ritmo | `20` |

## 4. As competências × onde aparecem

| Competência | Arquivo | Conteúdo mínimo presente |
|---|---|---|
| Métricas financeiras (LTV, churn, NRR, CAC) | `06-metricas-financeiras.md`, `19-low-ticket-high-ticket.md` | fórmulas, exemplos numéricos, payback, CAC máximo |
| Engenharia de dados e RFM | `07-rfm-e-dados.md` | RFM, quintis, modelo de dados, SQL, coortes, qualidade |
| Agentes de IA e automação conversacional | `08-ia-e-automacao.md` | arquitetura, gatilhos, contexto, LGPD/WhatsApp, handoff, avaliação |
| Psicologia e vendas consultivas | `09-psicologia-e-vendas.md`, `12`, `13` | hábito, vieses com limite ético, SPIN, MEDDIC-lite, LAER |
| Oferta e precificação | `14-oferta-hormozi.md`, `19` | equação de valor, garantias, CAC/margem |
| Funil e escada de valor | `15-funis-e-escada-de-valor.md` | degraus, métricas, crenças |
| Negociação | `17-negociacao-voss.md` | ferramentas, Ackerman, limites éticos |
| Prospecção e disciplina de topo | `18-prospeccao-e-inteligencia-emocional.md` | 30 dias, taxas, cadência |
| Execução (EOS) | `20-tracao-eos.md` | VTO, rocks, scorecard, L10, IDS |

## 5. Checagem de "não deixar nada de fora"

- [x] As 10 leis do Customer Success estão nomeadas uma a uma.
- [x] As 8 fases de Coleman estão nomeadas, com objetivo e erro típico.
- [x] Os 4 papéis de Receita Previsível e os 3 tipos de lead estão definidos.
- [x] Os 5(+1) componentes de Dunford e os 10 passos estão listados.
- [x] As 3 regras do Mom Test e as 5 defesas estão presentes.
- [x] As autoridades de retenção (1–7) estão nomeadas, com obra, escopo e limite.
- [x] As 9 autoridades comerciais estão nomeadas, com obra, escopo e limite.
- [x] As competências têm arquivo próprio com conteúdo operacional.
- [x] Cada pilar do meta-prompt tem seção explícita.
- [x] Todo comando listado em `SKILL.md` §11 tem saída descrita.
- [x] Nenhum número de benchmark é apresentado como meta sem ressalva.
- [x] Toda faixa de conversão/CAC está marcada como premissa a validar.

## 6. Lacunas declaradas (honestidade de escopo)

1. **Sem benchmark proprietário:** a skill não traz base de comparação de mercado; usa a base do cliente.
2. **Sem integração pronta de ferramenta:** descreve o fluxo (CRM/CS/WhatsApp), não implementa conector.
3. **Sem jurisprudência:** LGPD é tratada como princípio operacional (consentimento, finalidade, opt-out), não como parecer jurídico.
4. **Sem dados do cliente:** qualquer número de exemplo é ilustrativo e está marcado como tal.
5. **The Brain Audit sem PDF:** a estrutura das 7 perguntas é referência externa, sem paginação verificada; confirme a edição antes de citar trecho.
6. **PDFs em tradução:** as obras em português (D02–D10) são traduções publicadas; termos originais podem divergir. Cite o conceito, não a palavra isolada.
7. **Faixas de mercado (arquivo 19):** preço, conversão e reembolso são premissas declaradas, não pesquisa auditada.
