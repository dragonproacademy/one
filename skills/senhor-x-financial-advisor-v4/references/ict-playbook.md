# ICT / Smart Money Playbook + Filtro de Regime (Refinado pelo Senhor X)

Este playbook destila os conceitos operacionais de maior probabilidade do modelo ICT 2022 e adiciona um filtro quantitativo de volatilidade para eliminar dias travados (Seek & Destroy).

## 1. Premissa Central: Tempo, Preco e Regime

- **Preco sem Tempo e ruido; Tempo sem Preco e armadilha; Setup sem Regime de Volatilidade e doacao de stop.**
- O mercado faz apenas duas coisas: **buscar liquidez** (stops acima de topos ou abaixo de fundos) ou **rebalancear ineficiencias** (Fair Value Gaps / Liquidity Voids).
- **Fluxo de Liquidez:** Liquidez Externa (ERL - topos/fundos antigos) puxa o preco para Liquidez Interna (IRL - FVGs/OBs) e vice-versa.

## 2. Filtro Objetivo de Regime de Mercado (Anti-Chop)

Antes de buscar qualquer entrada, meca o **ATR(14) Diario** e o **Range Asiatico (20:00 - 00:00 NY)** (sincronizado com o HUD Pine Script):

- **Regime Favoravel (Sinal Verde - 15% a 60% do ATR Diario | Zona Ideal: 20% a 45%):** Indica acumulacao limpa pronta para Judas Swing e expansao em Londres/NY.
- **Regime Esticado / Exausto (Sinal Amarelo - acima de 60% do ATR Diario):** Grande parte da energia diaria ja foi gasta; evite reversoes contra a tendencia em Londres e opere apenas continuacoes claras em NY.
- **Regime Travado / Seek & Destroy (Sinal Vermelho - abaixo de 15% do ATR Diario - Proibido Operar):**
  - Mercado morto / pre-FOMC OU preco preso no meio (40% a 60%) do range do dia anterior com pavios longos para os dois lados.
  - Ficar de fora em dias Seek & Destroy elimina cerca de 30% a 40% dos stops desnecessarios.

## 3. Horarios de Operacao (Killzones - Horario de NY / EST)

- **Asia (20:00 - 00:00):** Consolidacao e construcao de liquidez (Asian Range). Evite operar rompimentos aqui.
- **London Open (02:00 - 05:00):** Alta probabilidade de formar a minima do dia (em dias de alta) ou a maxima do dia (em dias de baixa) via manipulacao (Judas Swing).
- **New York Open (07:00 - 10:00) e AM Session (08:30 - 11:00):** Janela principal para futuros de indices (ES/NQ) e pares de USD. Atencao redobrada as 08:30 (noticias) e 09:30 (abertura das acoes).
- **NY Lunch (12:00 - 13:30):** Evite novas entradas. Periodo de consolidacao e manipulacao.
- **NY PM Session (13:30 - 16:00):** Continuacao ou reversao da tendencia da manha.

## 4. Vies Diario (Daily Bias) e Narrativa

Antes de abrir qualquer grafico menor, responda em 3 passos (Graficos Semanal, Diario e 4H):

1. **Qual liquidez acabou de ser capturada?** (PDH/PDL - Maxima/Minima do dia anterior, PWH/PWL ou topo/fundo de sessao).
2. **Onde esta o proximo Draw on Liquidity (DOL)?** Qual pool de liquidez (EQH/EQL, PDH/PDL) ou FVG aberto esta atraindo o preco?
3. **Estamos em Premium ou Discount?** Trace o range atual:
   - Acima de 50% (Premium): Procure apenas vendas.
   - Abaixo de 50% (Discount): Procure apenas compras.
   - Zona OTE (Optimal Trade Entry): Retracao entre 62% e 79% (ponto doce em 70,5%) alinhada com FVG ou Order Block.

## 5. Power of 3 (AMD) e Judas Swing

Toda vela diaria ou semanal de tendencia segue tres fases:

1. **Accumulation (Acumulacao):** Consolidacao proxima ao preco de abertura (Midnight Open 00:00 NY ou 08:30 NY).
2. **Manipulation (Manipulacao / Judas Swing):** Movimento falso contra a tendencia real para varrer stops do varejo (abaixo da abertura em dia de alta; acima da abertura em dia de baixa).
3. **Distribution (Distribuicao / Expansao):** Movimento real em direcao ao DOL oposto.

## 6. Modelo de Entrada Padrao (ICT 2022 - Setup A+)

Execute apenas quando os 6 criterios abaixo estiverem alinhados:

1. **Regime Validado:** Mercado fora de condicao Seek & Destroy (Sinal Verde ou Amarelo com contexto).
2. **Contexto e Tempo:** Vies diario definido + horario dentro de uma Killzone (ex: 08:30 - 11:00 NY).
3. **Varredura de Liquidez (Liquidity Sweep):** O preco varre um nivel relevante (PDH/PDL, maxima/minima de Londres ou Asia, EQH/EQL) ou toca um PD Array de tempo grafico maior (1H/4H/Diario).
4. **Deslocamento e Quebra de Estrutura (MSS + Displacement):** No grafico de 5m a 1m, o preco reverte com forca (velas grandes com corpo cheio, nao apenas pavio) quebrando o ultimo topo/fundo de curto prazo e deixando um **Fair Value Gap (FVG)** visivel.
5. **Retorno a Zona de Valor:** Coloque ordem limite no FVG (ou Order Block / Breaker Block confluente) localizado em Discount (para compras) ou Premium (para vendas) da perna de deslocamento.
6. **Alvo (Low-Hanging Fruit):** Mire na liquidez oposta de baixa resistencia (LRLR) com risco/retorno minimo de 1:2.

## 7. Filtros de Protecao (Dias Tabu e Confirmacoes)

- **SMT Divergence:** Use divergencia entre ativos correlacionados (ex: ES vs NQ, EURUSD vs GBPUSD) apenas como confirmacao extra em pontos de virada, nunca como gatilho isolado.
- **Dias Tabu:** Evite operar antes de anuncios de alto impacto (FOMC, CPI, NFP). Aguarde pelo menos 10 minutos apos a noticia para a liquidez estabilizar. Em semanas de NFP, reduza exposicao na quinta e sexta-feira.
- **Regra de Ouro:** Se nao houver FVG claro ate o grafico de 1 minuto apos o MSS, **nao ha trade**. Ficar de fora e uma posicao vencedora.
