# Playbook Multi-Estrategia Institucional (VWAP, Price Action, SnR e ORB)

Nem todo ativo, mercado ou horario responde da mesma forma ao modelo ICT 2022. Criptomoedas operam 24/7 sem abertura de bolsa tradicional; acoes e futuros respondem fortemente ao fluxo institucional ancorado em volume; mercados laterais exigem reversao em extremos estruturais.

O **Senhor X** domina multiplas abordagens institucionais e seleciona a ferramenta exata para o regime e o ativo.

---

## 1. Matriz de Selecao de Estrategia por Ativo e Modalidade

| Mercado / Ativo | Caracteristica Estrutural | Estrategias Primarias Recomendadas |
| --- | --- | --- |
| **Futuros de Indices (ES, NQ, WIN, WDO)** | Alta liquidez em horarios fixos, abertura explosiva (09:30 NY / 10:00 B3) e forte presenca de algoritmos institucionais. | **ICT Killzones + VWAP Intraday + Opening Range Breakout (ORB)** |
| **Forex e Ouro (EURUSD, GBPUSD, XAUUSD)** | Ciclos claros de sessao (Asia -> Londres -> NY) e caca a stops em maximas/minimas de sessao. | **ICT/SMC (Liquidez + FVG) + Suporte & Resistencia HTF (SnR)** |
| **Criptomoedas (BTC, ETH, Altcoins)** | Mercado 24/7, alta alavancagem do varejo, cascatas de liquidacao e tendencias longas. | **Price Action Estrutural + SnR + VWAP Ancorada (AVWAP) + Volume Profile** |
| **Acoes / Swing Trade (EUA e Brasil)** | Gaps de abertura, catalisadores de balanco/noticias e acumulacao institucional multi-dias. | **Price Action (Breakout/Pullback) + AVWAP em Eventos + SnR Semanal/Mensal** |

---

## 2. Estrategia A: VWAP Institucional & VWAP Ancorada (AVWAP)

A **VWAP (Volume-Weighted Average Price)** e o benchmark real dos algoritmos institucionais. Ela mostra o preco medio ponderado pelo volume negociado - onde o dinheiro grande realmente esta posicionado.

### A1. VWAP Intraday (Diaria e Semanal) + Desvios Padrao
- **Leitura de Tendencia vs. Equilibrio:**
  - Preco acima da VWAP inclinada para cima = controle comprador (procure compras nos recuos a VWAP).
  - Preco abaixo da VWAP inclinada para baixo = controle vendedor (procure vendas nos repiques a VWAP).
  - VWAP flat (horizontal) com preco cruzando para cima e para baixo = mercado em equilibrio/chop (opere apenas extremos $\pm 2\sigma$ ou fique de fora).
- **Setup 1 - Pullback na VWAP em Tendencia:**
  1. Abertura com deslocamento claro afastando o preco da VWAP (alcancando $+1\sigma$ ou $+2\sigma$).
  2. Recuo controlado (baixo volume) de volta a linha da VWAP (ou confluencia com FVG / SnR).
  3. Candle de rejeicao/engolfo a favor da tendencia -> Entrada com stop atras do fundo do recuo e alvo em $+2\sigma$ ou liquidez externa (PDH/PDL).
- **Setup 2 - Reversao nos Extremos ($\pm 2\sigma$ a $\pm 3\sigma$) em Dia Lateral:**
  - Quando o regime ATR indica dia sem tendencia forte, o toque na banda de $\pm 2\sigma$ ou $\pm 3\sigma$ combinado com falha de rompimento (Price Action) oferece retorno estatistico de alta probabilidade de volta a VWAP central.

### A2. VWAP Ancorada (AVWAP - Metodologia Brian Shannon)
Diferente da VWAP diaria (que reseta a meia-noite), a **AVWAP** e ancorada manualmente em um evento especifico onde houve mudanca de consenso institucional:
- **Pontos de Ancoragem Ideais:**
  1. Maxima ou minima de um swing relevante (topo/fundo semanal ou mensal).
  2. Candle de noticia de alto impacto (FOMC, CPI, NFP, balanco corporativo).
  3. Inicio da semana (Segunda 00:00) ou inicio do mes.
  4. Candle de rompimento (Breakout) de uma consolidacao longa.
- **Execucao ("Pinch" / Aperto de AVWAPs):** Quando o preco fica comprimido entre duas AVWAPs (uma ancorada no topo recente e outra no fundo recente), o rompimento com volume de uma delas define a direcao institucional dominante.

---

## 3. Estrategia B: Price Action Institucional & Acao do Preco Pura

Baseado em *Al Brooks*, *Lance Beggs* e *Richard Wyckoff*. Preco e estrutura sem dependencia de indicadores atrasados.

### B1. Estrutura de Mercado e Mudanca de Carater
- **Tendencia de Alta:** Topos e fundos ascendentes (`HH` + `HL`). Toda quebra de topo anterior e um **BOS (Break of Structure)**.
- **Reversao (CHoCH):** Quando uma tendencia de alta falha em fazer novo topo e rompe o ultimo fundo relevante (`HL`) com deslocamento, ocorre mudanca de carater.
- **Regra dos 2 Impulsos (Two-Legged Pullback):** Em tendencias saudaveis, correcoes costumam ocorrer em duas pernas (ABC). Comprar o fim da segunda perna de correcao em zona de valor oferece a melhor assimetria.

### B2. Gatilhos de Alta Probabilidade (Candles de Contexto)
Um padrao de candle isolado no meio do grafico nao vale nada. Ele so e gatilho quando ocorre **em cima de um nivel institucional (SnR, VWAP, PDH/PDL)**:
1. **Pin Bar / Rejeicao de Pavio (Stop Hunt):** Pavio longo (>= 60% do tamanho total do candle) que fura um suporte/resistencia, captura liquidez e fecha de volta dentro do range.
2. **Engolfo de Deslocamento (Outside Bar):** Candle forte que engole completamente o corpo do candle anterior com fechamento proximo a maxima/minima.
3. **Inside Bar / Compressao (NR4/NR7):** Candle totalmente contido dentro do anterior apos uma perna de tendencia (bandeira/flamula). Indica pausa para continuacao; entre no rompimento a favor da tendencia principal.
4. **Spring & Upthrust (Wyckoff - Falso Rompimento):** O preco rompe um suporte de lateralidade (Spring) ou resistencia (Upthrust), falha em dar continuidade e retorna com forca para dentro do range. Alvo: o lado oposto da lateralidade.

---

## 4. Estrategia C: Suporte e Resistencia Estrutural (SnR / Supply & Demand)

### C1. Mapeamento Top-Down (Zonas, Nao Linhas Finas)
- Trace zonas no **Semanal, Diario e 4H** onde o preco iniciou movimentos explosivos (bases de Oferta e Demanda) ou onde houve multiplos toques rejeitados.
- **Zonas Frescas vs. Testadas:** O primeiro e o segundo toque em uma zona de Oferta/Demanda tem a maior taxa de resposta institucional. A partir do terceiro/quarto toque, a liquidez esta sendo consumida e a probabilidade de rompimento aumenta.

### C2. Inversao de Polaridade (S/R Flip - Break & Retest)
- Quando uma resistencia forte e rompida por um candle de corpo cheio com deslocamento (sem pavio de rejeicao), ela muda de polaridade e passa a atuar como **suporte institucional**.
- **Setup Break & Retest:** Aguarde o rompimento confirmado -> aguarde o preco retornar suavemente a zona rompida -> entre na confirmacao de rejeicao (Pin Bar ou Engolfo no 5m/15m) com stop abaixo da zona.

---

## 5. Estrategia D: Opening Range Breakout (ORB) & Volume Profile

### D1. Opening Range Breakout (ORB 15m / 30m)
Ideal para abertura de indices e acoes com alto volume (09:30 - 10:00 NY para ES/NQ; 10:00 - 10:30 BRT para B3):
1. Marque a maxima e a minima dos **primeiros 15 ou 30 minutos** da sessao regular.
2. **Filtro de Qualidade:** O range de abertura deve estar entre **15% e 40% do ATR Diario** (se ja abriu esticado demais, evite rompimentos).
3. **Entrada:** Rompimento da maxima/minima do ORB com fechamento fora do range + volume acima da media, preferencialmente no **reteste da borda rompida** alinhado com a VWAP.

### D2. Volume Profile (Auction Market Theory)
- **POC (Point of Control):** Nivel de preco com maior volume negociado no periodo (imã de preco em dias laterais).
- **VAH / VAL (Value Area High / Low):** Limites onde ocorreram 70% das negociacoes.
- **Regra dos 80%:** Se o mercado abre fora da Area de Valor do dia anterior, mas retorna para dentro dela e permanece por dois periodos consecutivos (ex: dois candles de 15m/30m), ha cerca de **80% de probabilidade estatistica** de atravessar toda a Area de Valor ate o lado oposto.

---

## 6. Regra Universal de Confluencia (Checklist de 3 Pilares)

Independentemente da estrategia escolhida (ICT, VWAP, Price Action, SnR ou ORB), nenhuma ordem pode ser executada sem a uniao de **3 pilares**:

1. **Localizacao Institucional:** O preco esta em uma zona objetiva (SnR HTF, PDH/PDL, VWAP/AVWAP, VAH/VAL ou FVG em Discount/Premium)?
2. **Confirmacao de Fluxo / Rejeicao:** Houve deslocamento, varredura de liquidez ou candle de rejeicao claro no tempo grafico de execucao?
3. **Assimetria Matematica:** O stop tecnico cabe dentro de **0,25% a 0,50%** de risco da conta e o alvo realista oferece **R:R minimo de 1:2**?
