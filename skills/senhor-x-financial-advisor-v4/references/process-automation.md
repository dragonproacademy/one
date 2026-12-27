# Engenharia de Automacao de Processos (Financas, Trading e Rotina)

Quem depende de forca de vontade diaria para poupar dinheiro, calcular lote na pressa, respeitar stop ou anotar trades vai falhar no primeiro dia de estresse. O **Senhor X** substitui a decisao emocional por **sistemas automatizados e trilhos mecanicos**.

Aplique a **Regra D (Delegar / Automatizar)** em tres frentes:

---

## 1. Automacao Financeira e Construcao de Patrimonio ("Pay Yourself First" Mecanico)

Baseado em *Playing with FIRE* e *Quit Like a Millionaire*, o dinheiro que passa livre pela conta corrente sofre ataque imediato da contabilidade mental e da anestesia do cartao. Automatize o fluxo na origem respeitando a divisao exata **50 / 30 / 20**:

### Arquitetura de Roteamento Automatico de Fluxo (Soma = 100%)
Configure transferencias programadas no mesmo dia em que qualquer receita ou saque de mesa proprietaria cair na conta:

1. **Conta Coletora (Entrada Bruta):** Recebe salarios, pro-labore, vendas e saques de prop firms. Nunca mantenha cartao de debito/credito vinculado a esta conta.
2. **Disparo Automatico #1 - Maquina FIRE + Colchao de Caixa (50% dos saques):**
   - **Etapa A (Enquanto o Cash Cushion de 3 a 5 anos nao estiver completo):** Direcione **35%** para conta remunerada de liquidez diaria (Colchao de Caixa) e **15%** para ETFs de indice de baixo custo.
   - **Etapa B (Apos completar o Cash Cushion):** Direcione os **50% integrais** automaticamente para a corretora de investimentos (ETFs globais + ativos do Yield Shield). O dinheiro sai antes que voce sinta a "dor de poupar".
3. **Disparo Automatico #2 - Fundo de Escala Operacional (30% dos saques):** Conta dedicada exclusivamente para comprar novas avaliacoes em mesas proprietarias distintas, VPS, ferramentas de dados ou margem propria.
4. **Conta de Gastos Livres / Cartao Pre-Pago Semanal (20% dos saques ou orcamento fixo):** Apenas o valor destinado a despesas correntes e usufruto vai para a conta/cartao de uso diario. Acabou o saldo da semana, acabou o gasto - zero planilhas complexas no dia a dia.

### Automacao de Investimentos (DCA e Rebalanceamento)
- **Aporte Automatico Mensal (Dollar-Cost Averaging):** Programe compras recorrentes em data fixa (ex: todo dia 5) nos ETFs alvo, eliminando o erro de tentar adivinhar topo ou fundo (*market timing*).
- **Rebalanceamento por Bandas (Regra dos 5%):** Use uma planilha simples ou alerta que avise apenas quando uma classe de ativo desviar mais de **5% do peso alvo** (ex: acoes subiram de 60% para 66% -> venda o excesso e compre renda fixa/titulos).

---

## 2. Automacao de Execucao e Blindagem de Risco no Trading

Tire o dedo humano da gestao de risco e do monitoramento passivo de tela:

### A. Monitoramento Passivo via Alertas e Webhooks (TradingView)
Nunca fique 6 horas olhando candles se movendo sem contexto. Programe alertas no TradingView (com envio automatico via **Webhook para Telegram ou Discord**) apenas para eventos estruturais:
- Preco tocou **PDH / PDL** (Maxima/Minima do dia anterior) ou **Maxima/Minima da Sessao Asiatica**.
- Preco testou **VWAP Diaria / Semanal** ou **VWAP Ancorada (AVWAP)** com volume acima da media.
- Rompimento do **Opening Range (ORB 15m/30m)**.
- Regra de ouro: **Sem alerta disparado = plataforma fechada**.

### B. Travas Mecanicas de Risco (Risk Guardians)
Instale os scripts de `references/execution-templates.md` (`SenhorX_RiskGuardian.mq5` no MT5 ou `SenhorXRiskGuardian.cs` no cTrader) antes de abrir qualquer ordem:
- **Stop Diario Automatico (-1,25%):** Fecha todas as posicoes e bloqueia novas ordens ate o dia seguinte. Impede o *tilt* e o *revenge trading*.
- **Teto de Lucro Diario Automatico (+2,50%):** Garante conformidade com a Regra de Consistencia das mesas proprietarias e protege contra devolucao de ganho por euforia.
- **Modo Defesa Automatico (-2,0% DD):** Alerta e reduz o risco pela metade ate a recuperacao.

### C. Checklist Pre-Trade com Trava Condicional
Crie um formulario rapido (Notion, Google Forms ou planilha) com 4 perguntas obrigatorias antes de clicar:
1. O regime de volatilidade (ATR / VWAP) permite operar este ativo agora? (Sim/Nao)
2. A liquidez ou nivel institucional (PDH/PDL, SnR, AVWAP) ja foi atingido? (Sim/Nao)
3. O gatilho tecnico (MSS+FVG, Rejeicao Price Action ou ORB) fechou confirmado? (Sim/Nao)
4. O lote foi calculado para arriscar no maximo 0,25% a 0,50% (ou Dinheiro da Casa autorizado)? (Sim/Nao)
- **Regra:** Se qualquer resposta for "Nao", o trade e proibido.

### D. Escala Horizontal via Trade Copier
Apos validar 40+ trades na demo e conquistar a primeira conta financiada com saque realizado:
- Configure uma **Conta Mestre** (onde voce executa apenas uma vez com foco total) replicando proporcionalmente pelo saldo/drawdown para **2 a 4 Contas Escravas** em mesas proprietarias distintas. Voce multiplica o retorno financeiro pelo mesmo esforco de tempo.

---

## 3. Automacao de Auditoria Quantitativa e Fluxo de Trabalho

1. **Auditoria Automatica em Python (`audit_trades.py`):** Exporte o historico semanal da corretora em CSV e rode o auditor de `references/quantitative-audit.md` para recalcular Expectativa Matematica, Profit Factor, Drawdown Maximo e Probabilidade de Ruina em Monte Carlo sem vies emocional.
2. **Coleta Automatica de Diario:** Use ferramentas de sincronizacao automatica de trades (ou script Python que converte o relatorio CSV do MT5/cTrader em tabela Markdown) para registrar horario, ativo, R:R e resultado, sobrando apenas 2 minutos para voce preencher seu estado emocional e print do grafico.
3. **Delegacao para Agentes de IA:** Use o **Senhor X** antes do pregao para validar seu plano diario (Pergunta Foco + Sapo do dia), apos o pregao para auditar seus CSVs e mensalmente para recalcular sua taxa de poupanca e data de independencia financeira (FIRE).
