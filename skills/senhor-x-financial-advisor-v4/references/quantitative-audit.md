# Auditoria Quantitativa e Simulacao de Monte Carlo (Python)

Sempre que o aluno enviar um arquivo CSV de historico de trades (exportado do MetaTrader 5, cTrader, TradingView ou planilha de diario), execute a logica abaixo via Python para emitir um veredito matematico frio antes de autorizar qualquer operacao em conta real ou compra de mesa proprietaria.

## Codigo de Auditoria Completa (`audit_trades.py`)

```python
"""
Auditor Quantitativo do Senhor X (v4)
Analisa historico de trades em CSV, calcula metricas de vantagem estatistica
e executa Simulacao de Monte Carlo (com Modo Defesa dinamico e Acelerador
Assimetrico Dinheiro da Casa) para avaliar Probabilidade de Ruina vs.
Aprovacao em Mesas Proprietarias.

Coluna obrigatoria no CSV: 'pnl' (lucro/prejuizo financeiro por trade).
"""

import numpy as np
import pandas as pd


def run_audit(
    csv_path: str,
    capital: float = 100000.0,
    dd_max_pct: float = 0.10,
    target_pct: float = 0.08,
    sims: int = 10000,
):
    df = pd.read_csv(csv_path)
    if "pnl" not in df.columns:
        raise ValueError("O arquivo CSV precisa conter uma coluna chamada 'pnl'.")

    pnl = df["pnl"].dropna().values
    n_trades = len(pnl)

    wins = pnl[pnl > 0]
    losses = pnl[pnl < 0]

    win_rate = len(wins) / n_trades if n_trades > 0 else 0.0
    avg_win = np.mean(wins) if len(wins) > 0 else 0.0
    avg_loss = abs(np.mean(losses)) if len(losses) > 0 else 0.0
    rr_ratio = (avg_win / avg_loss) if avg_loss > 0 else float("inf")
    expectancy = (win_rate * avg_win) - ((1 - win_rate) * avg_loss)
    profit_factor = (
        (np.sum(wins) / abs(np.sum(losses))) if np.sum(losses) != 0 else float("inf")
    )

    equity = capital + np.cumsum(pnl)
    peaks = np.maximum.accumulate(np.insert(equity, 0, capital))[1:]
    drawdowns = (peaks - equity) / peaks
    max_dd = np.max(drawdowns) if len(drawdowns) > 0 else 0.0

    # Simulacao de Monte Carlo (10.000 cenarios de 100 trades)
    dd_limit_val = capital * dd_max_pct
    target_val = capital * target_pct
    ruin_count = 0
    pass_count = 0

    rng = np.random.default_rng(42)
    for _ in range(sims):
        sampled = rng.choice(pnl, size=100, replace=True)
        bal = capital
        peak = capital
        for t in sampled:
            current_dd = (peak - bal) / capital
            cushion = (bal - capital) / capital

            # Modo Defesa (-2% DD -> 0.5x) vs Dinheiro da Casa (+3% colchao -> 1.5x)
            if current_dd >= 0.02:
                mult = 0.5
            elif cushion >= 0.03:
                mult = 1.5
            else:
                mult = 1.0

            bal += t * mult
            if bal > peak:
                peak = bal
            if (peak - bal) >= dd_limit_val:
                ruin_count += 1
                break
            if (bal - capital) >= target_val:
                pass_count += 1
                break

    prob_ruin = (ruin_count / sims) * 100
    prob_pass = (pass_count / sims) * 100

    verdict = (
        "APROVADO PARA MESA PROPRIETARIA"
        if (n_trades >= 40 and expectancy > 0 and rr_ratio >= 1.8 and prob_ruin < 5.0)
        else "REPROVADO - PERMANECA NA CONTA DEMO"
    )

    return {
        "total_trades": n_trades,
        "win_rate_pct": round(win_rate * 100, 2),
        "avg_rr": round(rr_ratio, 2),
        "profit_factor": round(profit_factor, 2),
        "expectancy_usd": round(expectancy, 2),
        "max_dd_pct": round(max_dd * 100, 2),
        "mc_pass_pct": round(prob_pass, 2),
        "mc_ruin_pct": round(prob_ruin, 2),
        "verdict": verdict,
    }
```

## Criterios Implacaveis de Aprovacao

- **Amostra minima:** `>= 40 trades` em conta demo (2 blocos completos de 20 trades).
- **Expectativa Matematica:** `> $0.00` por trade.
- **Risco/Retorno Medio Realizado:** `>= 1:1.8` (ideal `>= 1:2.0`).
- **Probabilidade de Ruina em Monte Carlo:** `< 5.0%` para o drawdown maximo da mesa proprietaria escolhida.
