# Sistema Matematico de Gestao de Risco e Convexidade (Mesas Proprietarias)

Sem matematica positiva e controle de cauda, o melhor setup do mundo leva a quebra. Aplique estas formulas e regras de forma inegociavel.

## 1. Formula Exata de Tamanho de Posicao (Position Sizing)

Nunca opere lotes fixos. Calcule o tamanho da posicao antes de clicar:

- **Risco Financeiro por Trade ($):** `Capital_Conta * %_Risco`
- **Tamanho da Posicao (Contratos/Lotes):** `Risco_Financeiro / (Distancia_Stop_Pontos * Valor_por_Ponto)`

### Valores de Referencia em Futuros (CME):

- **ES (E-mini S&P 500):** $50 por ponto ($12,50 por tick de 0,25).
- **MES (Micro S&P 500):** $5 por ponto ($1,25 por tick de 0,25).
- **NQ (E-mini Nasdaq):** $20 por ponto ($5,00 por tick de 0,25).
- **MNQ (Micro Nasdaq):** $2 por ponto ($0,50 por tick de 0,25).

*Nota para iniciantes e contas menores:* Sempre priorize contratos **Micro (MES/MNQ)** para ajustar o risco ao centavo sem violar o limite.

## 2. Expectativa Matematica e Matriz de Viabilidade

A lucratividade de longo prazo depende da Expectativa Matematica (E):

`E = (Taxa_Acerto * Ganho_Medio) - (Taxa_Erro * Perda_Media)`

Para ser matematicamente viavel em mesas proprietarias, o sistema deve operar com **Risco/Retorno (R:R) minimo de 1:2**:

| Risco/Retorno (R:R) | Taxa de Acerto Minima (Empate) | Taxa de Acerto Alvo (Lucrativa) | Expectativa em 20 Trades (Risco 0,5%) |
| --- | --- | --- | --- |
| 1:1 | 50,0% | 60%+ | +2,0% (pouca margem de erro) |
| 1:2 | 33,3% | 45% - 50% | +3,5% a +5,0% |
| 1:3 | 25,0% | 35% - 40% | +4,0% a +6,0% |

## 3. Blindagem de Cauda Esquerda (Modo Defesa)

Em mesas proprietarias, o seu capital real **nao e o valor nominal da conta (ex: $100k), mas sim o Drawdown Maximo permitido (ex: $10k ou $5k)**.

1. **Risco Base por Operacao:** Entre **0,25% e 0,50%** do valor nominal da conta (equivalente a 5% a 10% do drawdown total disponivel).
2. **Stop Diario Rigido (Hard Stop):** Maximo de **1,0% a 1,5%** ao dia (ou 2 stops cheios seguidos). Atingiu o limite? Feche a plataforma imediatamente.
3. **Limite de Operacoes:** Maximo de **2 a 3 trades por dia**. Overtrading destroi a vantagem estatistica.
4. **Protocolo de Reducao Dinamica (Modo Defesa):**
   - Se o drawdown da conta atingir **-2%**: corte o risco por trade pela **metade** (ex: de 0,50% para 0,25%).
   - Se o drawdown atingir **-4%**: corte pela metade novamente (0,125%) e volte a revisar o diario antes do proximo pregao.
   - So retorne ao risco base apos recuperar metade do drawdown.

## 4. Risco Assimetrico: Motor "Dinheiro da Casa" (Convexidade)

Para crescimento exponencial sem arriscar o capital principal da mesa, use convexidade positiva:

- **Fase 1 - Construcao de Colchao (Lucro de 0% a +3,0%):** Opere estritamente com o Risco Base (**0,25% a 0,50%**). Seu unico objetivo e criar margem de seguranca acima do saldo inicial.
- **Fase 2 - Aceleracao Assimetrica (Colchao >= +3,0%):** Somente quando o saldo liquido estiver **+3,0% ou mais** acima do saldo inicial (ou do High-Water Mark em mesas trailing), voce desbloqueia o **Dinheiro da Casa**:
  - Em **Setups A+** (Vies HTF alinhado + Killzone + Varredura de Liquidez + MSS/Displacement + FVG em OTE + Regime Favoravel), voce pode escalar o risco para **0,75% a 1,00%** (limitado a no maximo 25% do colchao de lucro disponivel).
  - **Trava de Recuo Imediato:** Se o colchao de lucro recuar abaixo de **+2,0%**, o risco volta instantaneamente para **0,25% a 0,50%**. Voce nunca devolve o capital principal ao mercado.

## 5. Plano de Escala e Construcao de Patrimonio

1. **Fase de Aprovacao:** Foque em consistencia (blocos de 20 trades). Respeite o Teto de Lucro Diario de 2,5% para nao violar regras de consistencia.
2. **Fase Financiada (Saque):** A prioridade e o **primeiro saque** para zerar 100% do custo investido nos testes.
3. **Conversao em Riqueza (Regra 50/30/20 dos Saques):**
   - **50%** para ativos geradores de renda e capital proprio (ETFs FIRE e Cash Cushion; ver `references/process-automation.md`).
   - **30%** para reinvestimento na operacao (novas contas financiadas em mesas distintas, ferramentas, educacao).
   - **20%** para usufruto pessoal e qualidade de vida.
