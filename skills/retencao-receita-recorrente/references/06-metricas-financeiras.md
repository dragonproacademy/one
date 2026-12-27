# Métricas financeiras de base — LTV, churn, NRR, CAC

Regra desta skill: **toda métrica tem fórmula, população, período e dono.** Benchmark de mercado é referência de ordem de grandeza, nunca meta automática — a sua base é a única fonte válida para decisão.

## 1. Receita recorrente: vocabulário

| Termo | Definição | Cuidado |
|---|---|---|
| **MRR** | Receita recorrente mensal normalizada | Não misture setup, serviços e uso variável sem separar |
| **ARR** | MRR × 12 (ou soma de contratos anuais) | Não anualize receita não recorrente |
| **ARPA** | MRR / contas ativas | Diga se é por conta ou por usuário |
| **ARPU** | Receita / usuários ativos | Diferente de ARPA em produtos multiusuário |
| **Expansão** | Aumento de MRR na base (upsell, seats, uso) | Só conta se for recorrente |
| **Contração** | Redução de MRR sem saída (downgrade) | Separe de churn |
| **Churn** | Perda de conta (logo) ou de receita (MRR) | Nunca some as duas coisas |

## 2. Churn

```
Churn de logo (mensal)   = contas canceladas no mês / contas ativas no início do mês
Churn de receita (mensal)= MRR cancelado no mês / MRR no início do mês
Churn anualizado         = 1 − (1 − churn mensal)^12
Churn de coorte          = contas da coorte M que cancelaram até hoje / contas da coorte M
```

Exemplo: 12 cancelamentos em 400 contas = **3,0% ao mês**; anualizado = 1 − 0,97^12 = **30,6%**.

Cuidados:
- Denominador é o **início** do período, não a média.
- Conta que reduziu plano não é churn: é contração.
- Churn de coorte é o único que compara populações justas.

## 3. Retenção líquida e bruta

```
NRR = (MRR início + expansão − contração − churn) / MRR início
GRR = (MRR início − contração − churn) / MRR início
```

Exemplo: início R$ 100.000; expansão R$ 8.000; contração R$ 3.000; churn R$ 6.000.
- NRR = (100.000 + 8.000 − 3.000 − 6.000) / 100.000 = **99%**
- GRR = (100.000 − 3.000 − 6.000) / 100.000 = **91%**

Leitura: GRR 91% significa que 9% da base vaza por ano — expansão de 8% quase cobre, mas a máquina ainda perde. NRR acima de 100% com GRR baixo é base sendo trocada, não retida.

## 4. LTV

```
LTV bruto      = ARPA / churn mensal
LTV com margem = (ARPA × margem bruta) / churn mensal
LTV com expansão = (ARPA × margem bruta) / (churn − expansão líquida), se expansão < churn
```

Exemplo: ARPA R$ 500, margem bruta 80%, churn 2%/mês → LTV = (500 × 0,8) / 0,02 = **R$ 20.000**.

Erros que invalidam o número:
- Usar receita em vez de margem (superestima 20–40% em SaaS típico).
- Usar churn de logo para LTV de receita.
- Ignorar expansão em modelo expansion-led.
- Calcular com churn de um mês atípico.

## 5. CAC e payback

```
CAC = (S&M do período) / (novos clientes no período)
CAC payback (meses) = CAC / (ARPA × margem bruta)
LTV/CAC = LTV com margem / CAC
```

Exemplo: CAC R$ 2.400, ARPA R$ 500, margem 80% → payback = 2.400 / 400 = **6 meses**; LTV/CAC = 20.000 / 2.400 ≈ **8,3×**.

Regra prática: payback acima de 12 meses exige capital e tolerância a risco; LTV/CAC abaixo de 3 costuma indicar aquisição caro ou retenção fraca — **distinga qual dos dois antes de cortar marketing**.

## 6. Eficiência de crescimento

```
Quick ratio = (novo MRR + MRR de expansão) / (MRR de churn + MRR de contração)
Magic number = ΔARR do trimestre / S&M do trimestre anterior
```

Exemplo: novo 12.000 + expansão 8.000 = 20.000; churn 6.000 + contração 3.000 = 9.000 → quick ratio **2,22** (cresce com folga). Magic number 300.000 / 150.000 = **2,0** (eficiente; acima de 1,5 sugere acelerar, abaixo de 0,75 sugere revisar o go-to-market).

## 7. Métricas de retenção operacional

| Métrica | Fórmula | Uso |
|---|---|---|
| TTV | mediana(dias entre contrato e primeiro resultado) | Preditor de churn |
| Ativação | contas que concluíram o marco de valor / contas novas | Qualidade do onboarding |
| Adoção | contas com uso semanal da função core / contas ativas | Profundidade |
| Profundidade de conta | usuários ativos / usuários licenciados | Risco de seat churn |
| Health score | Σ (sinal normalizado × peso) | Priorização de carteira |
| Taxa de renovação | renovações / renovações devidas | Previsibilidade |
| NPS | %promotores − %detratores | Sintoma, não causa |

## 8. Ponte de receita (o relatório que o CFO entende)

```
MRR inicial
+ novo
+ expansão
− contração
− churn
= MRR final
```

Toda variação de NRR precisa ser explicável por essa ponte, por segmento e por coorte. Se não fecha, há erro de dado — e decisão sobre dado errado custa caro.

## 9. Regras destiladas (SE/ENTÃO)

1. SE o LTV foi calculado sem margem bruta ENTÃO o número está inflado; recalcule.
2. SE NRR > 100% e GRR < 85% ENTÃO o crescimento depende de vender mais para poucos; risco de concentração.
3. SE o payback passa de 12 meses e o churn é alto ENTÃO crescer acelera a queima.
4. SE o CAC cai e o churn sobe na coorte seguinte ENTÃO o corte foi em qualidade, não em custo.
5. SE churn de logo e de receita contam histórias diferentes ENTÃO o problema está no mix de planos.
6. SE a ponte de MRR não fecha ENTÃO pare a análise e conserte o dado.
7. SE a meta é NRR sem meta de GRR ENTÃO a expansão vai mascarar vazamento.

## 10. Benchmarks: como usar

A literatura cita faixas (ex.: retenção 5% maior associada a ganho relevante de lucro, atribuído a Reichheld/Bain; NRR saudável acima de 100% em SaaS B2B). Use como **ordem de grandeza e hipótese**, com a fonte declarada — nunca como meta copiada. A referência válida é o seu histórico, o seu segmento e o seu estágio.
