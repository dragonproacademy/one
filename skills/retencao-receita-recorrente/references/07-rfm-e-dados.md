# Engenharia de dados e RFM — prever abandono antes da decisão

Tese: churn é o último evento de uma sequência. Quem enxerga a sequência (recência, frequência, valor, uso, suporte, cobrança) intervém antes de o cliente decidir sair.

## 1. RFM: definição operacional

| Dimensão | Pergunta | Cálculo típico |
|---|---|---|
| **R** (recência) | Quando foi a última interação com valor? | dias desde o último evento de uso/compra |
| **F** (frequência) | Com que regularidade? | sessões, pedidos ou transações nos últimos 90 dias |
| **M** (valor monetário) | Quanto vale? | MRR, receita acumulada ou margem no período |

Pontue cada dimensão em 1–5 por **quintil da própria base** (não por faixa fixa importada). Depois combine.

```
score_RFM = R×100 + F×10 + M
```

## 2. Segmentos e ação

| Segmento | Definição | Ação | Métrica de saída |
|---|---|---|---|
| Campeões | R4–5, F4–5, M4–5 | Indicação, case, conselho de clientes | 1 indicação ou 1 depoimento |
| Fiéis | R4–5, F3–5, M2–3 | Aumentar valor por uso | upgrade ou cross-sell em 60 dias |
| Potenciais | R3–4, F1–2, M3–5 | Onboarding dirigido | primeiro marco de valor |
| Em risco | R1–2, F3–5, M4–5 | Contato humano em 48h | retomada de uso em 14 dias |
| Adormecidos | R1–2, F1–2, M3–5 | Reativação com prova | 1 sessão em 30 dias |
| Perdidos | R1, F1, M1–2 | Automação de baixo custo + win-back sazonal | resposta ou opt-out |

Regra: **o quadrante não é o destino; é a fila.** Cada linha precisa de dono, canal, oferta e prazo.

## 3. Além do RFM: os sinais que realmente preveem

Ordene por poder preditivo observado na sua base (valide, não presuma):

1. Queda de uso relativa (ex.: −40% em 14 dias vs média da própria conta).
2. Perda do campeão (contato-chave inativo ou desligado).
3. Ticket de suporte crítico ou reincidente.
4. Falha de cobrança / atraso recorrente.
5. Não conclusão do marco de ativação.
6. Redução de seats ativos.
7. Silêncio em cadência (não respondeu 2+ toques).
8. Uso concentrado em uma única funcionalidade (fragilidade).

Um bom modelo usa 5–8 sinais e é **explicável**: o CSM precisa saber por que a conta está vermelha.

## 4. Modelo de dados mínimo

```
dim_conta        (conta_id, nome, segmento, plano, cidade, canal_aquisicao, vendedor_origem, data_entrada, status)
dim_contato      (contato_id, conta_id, papel, ativo, data_saida)
fato_assinatura  (conta_id, mrr, data_inicio, data_fim, motivo_churn, tipo_movimento)
fato_uso         (conta_id, usuario_id, evento, timestamp, funcionalidade)
fato_suporte     (ticket_id, conta_id, severidade, aberto_em, fechado_em, reincidente)
fato_financeiro  (conta_id, fatura_id, valor, vencimento, pago_em, status)
fato_contato     (conta_id, canal, data, objetivo, resultado, dono)
dim_calendario   (data, mes, trimestre, ano, dia_util)
```

Chaves: `conta_id` é a chave de tudo. Sem identidade única, RFM e health score mentem.

## 5. Coortes

- Coorte por **mês de entrada** (não por mês de atividade).
- Métricas por coorte: retenção de logo, retenção de receita, TTV, expansão acumulada.
- Compare sempre mesma idade de coorte (mês 1 com mês 1), nunca mês corrente com mês antigo.

```sql
-- retenção de logo por coorte (Postgres)
with base as (
  select conta_id, date_trunc('month', data_entrada) as coorte
  from dim_conta
), ativos as (
  select c.coorte,
         date_trunc('month', a.data_inicio) as mes,
         count(distinct a.conta_id) as contas
  from base c
  join fato_assinatura a using (conta_id)
  where a.data_fim is null or a.data_fim >= a.data_inicio
  group by 1,2
)
select coorte, mes, contas,
       contas::numeric / first_value(contas) over (partition by coorte order by mes) as retencao
from ativos order by 1,2;
```

## 6. RFM em SQL

```sql
with ult as (
  select conta_id,
         max(timestamp) as ultimo_evento,
         count(*) filter (where timestamp >= now() - interval '90 days') as freq,
         sum(valor) filter (where timestamp >= now() - interval '90 days') as monet
  from fato_uso group by 1
)
select conta_id,
       ntile(5) over (order by ultimo_evento asc)  as r,
       ntile(5) over (order by freq desc)          as f,
       ntile(5) over (order by monet desc)         as m
from ult;
```

Ajuste: quintil é frágil com base pequena; com menos de 200 contas, use tercis ou cortes de negócio.

## 7. Qualidade de dados (sem isso, nada vale)

- **Completude:** % de contas com MRR, segmento, data de entrada e motivo de churn preenchidos.
- **Unicidade:** uma conta, um registro (deduplicar por documento/domínio).
- **Consistência:** MRR do CRM = MRR do financeiro; divergência > 2% é incidente.
- **Atualidade:** uso com menos de 24h de atraso; tickets em tempo real.
- **Validade:** motivo de churn em taxonomia fechada, não texto livre.

Checklist de auditoria trimestral: 20 contas sorteadas, reconstruir o histórico à mão, comparar com o painel.

## 8. Do dado à decisão

1. Sinal → 2. Regra → 3. Ação → 4. Registro → 5. Aprendizado.

Sem o passo 4, não há como saber se o playbook funciona. Sem o 5, a empresa repete o mesmo playbook para sempre.

Métrica de valor do dado: **quantas contas em risco foram salvas por real gasto**, não quantidade de dashboards.

## 9. Regras destiladas (SE/ENTÃO)

1. SE a base tem menos de 200 contas ENTÃO use cortes de negócio, não quintis estatísticos.
2. SE o motivo de churn é texto livre ENTÃO crie taxonomia antes de qualquer análise.
3. SE o painel não fecha com o financeiro ENTÃO o painel não é fonte de decisão.
4. SE o modelo não é explicável ao CSM ENTÃO ele não será usado.
5. SE a coorte é comparada em idades diferentes ENTÃO a conclusão é inválida.
6. SE o evento de uso não tem `usuario_id` ENTÃO não há como medir profundidade de conta.
7. SE a intervenção não é registrada ENTÃO não há aprendizado, só atividade.
