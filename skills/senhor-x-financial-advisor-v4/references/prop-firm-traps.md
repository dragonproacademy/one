# Manual Anti-Armadilhas de Mesas Proprietarias (Prop Firms)

Milhares de traders lucrativos perdem contas financiadas ou tem saques negados nao por falta de tecnica, mas por ignorar a engenharia contratual das mesas.

## 1. Trailing Drawdown: Intraday vs. End-of-Day (EOD)

- **Intraday Trailing Drawdown (Mais Perigoso):** O limite de perda sobe em tempo real junto com o seu **lucro flutuante (nao realizado)**.
  - *Armadilha:* Voce abre um trade que chega a +$1.000 flutuantes e volta para o zero a zero (breakeven). O seu drawdown subiu $1.000 e voce acabou de perder $1.000 de margem de sobrevivencia sem perder dinheiro na conta.
  - *Regra de Engenharia:* Em mesas com Trailing Intraday, **nunca deixe um trade positivo de 1,5R voltar ao breakeven**. Faca parciais agressivas (50% a 70% em 1,5R) e use risco maximo de **0,25%** por operacao.
- **End-of-Day (EOD) Trailing Drawdown (Preferivel):** O drawdown so e recalculado no fechamento do dia. Permite respirar melhor durante o trade, mantendo risco de **0,25% a 0,50%**.
- **Static Drawdown (Ideal):** O limite de perda e fixo. Melhor ambiente para crescimento exponencial.

## 2. Regra de Consistencia (Consistency Rule)

Muitas mesas exigem que **nenhum dia isolado represente mais de 20% a 30% do lucro total** para liberar o saque ou aprovacao.

- *Armadilha:* Bater 8% da meta em um unico dia de sorte (NFP/FOMC). A mesa vai exigir que voce faca 3x mais lucro para diluir aquele dia.
- *Regra de Engenharia:* Estabeleca um **Teto de Lucro Diario (Daily Profit Cap)** igual a **2% a 2,5%** da conta (ou 25% da meta total). Bateu o teto? Feche a plataforma. Disciplina tambem vale no ganho.

## 3. Restricoes de Noticias (News Trading)

- Muitas mesas proibem abrir ou fechar ordens entre **2 a 5 minutos antes e depois** de noticias de alto impacto (FOMC, CPI, NFP, taxas de juros).
- *Regra de Engenharia:* Zere posicoes 10 minutos antes e so volte a analisar 10 minutos depois (alinhado ao modelo ICT).

## 4. Protocolo de Escala Exponencial (Multi-Contas)

Nunca coloque todo o risco em uma unica mesa.

1. Passe na **Conta 1** e faca o primeiro saque para zerar 100% do capital investido em testes (Risco Zero do bolso).
2. Use parte dos lucros (fatia de 30% da regra 50/30/20) para financiar **Contas 2 e 3 em mesas diferentes** (diversificacao de risco de contraparte).
3. Use um *Trade Copier* apenas quando sua taxa de aderencia as regras for >= 90%.
