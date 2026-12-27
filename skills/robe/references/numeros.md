# Calculadora de viabilidade

Objetivo: responder, com números do usuário, **quantas vendas e quantos leads a
meta exige, quanto custa cada venda e se sobra margem** — antes de gastar. Tudo
que não vier do usuário é premissa marcada `[Hipótese]`, com valor padrão dito
em voz alta.

## 1. Entradas

| Entrada | Símbolo | Se o usuário não tiver | Padrão de partida |
|---|---|---|---|
| Meta de faturamento no período | `M` | obrigatório | — |
| Ticket médio | `T` | use a oferta | — |
| Conversão lead → venda | `c` | peça uma estimativa; se não houver, use 5% e marque | 5% |
| Custo por lead | `CPL` | se for orgânico, use custo de tempo | 0 + horas |
| Custo variável por venda (entrega, taxas, comissão) | `v` | estime com o usuário | 15% de `T` |
| Custos fixos do período | `F` | opcional | 0 |
| Taxa de resposta da DM | `r` | se o canal for DM | 20% |
| Follow-up que converte | `f` | quantos toques | 3 |

## 2. Fórmulas (ordem de cálculo)

```
vendas necessárias      V  = M / T
leads necessários       L  = V / c
investimento em mídia   I  = L × CPL
margem por venda        m  = T − v
custo por venda (CAC)   CAC = (I + custo de tempo) / V
resultado do período    R  = (V × m) − I − F
ponto de equilíbrio     V* = F / m            (vendas para não perder dinheiro)
retorno sobre anúncio   ROAS = M / I          (quando I > 0)
```

Para DM/WhatsApp, troque `L = V / c` por:

```
conversas necessárias   C = V / (c / r)     quando c já é conversa→venda
DMs necessárias         D = C / r
```

Se o canal é orgânico, o "custo por lead" é tempo: `horas × valor/hora`. Diga
isso — lead orgânico não é grátis.

## 3. Cenários (multiplicadores convencionais, declarados)

| Cenário | Conversão | CPL | Ticket | Quando usar |
|---|---|---|---|---|
| Pessimista | `c × 0,6` | `CPL × 1,3` | `T × 0,9` | Primeira vez no canal, público frio |
| Provável | `c` | `CPL` | `T` | Canal já testado com dado próprio |
| Otimista | `c × 1,3` | `CPL × 0,8` | `T × 1,05` | Público quente, prova forte, oferta testada |

Os multiplicadores são **convenção de planejamento**, não dado do usuário. Escreva
`[Hipótese]` ao lado de cada número que nasceu deles.

## 4. Sensibilidade (o que realmente decide)

Para cada variável, calcule o resultado com ±20% e ordene pelo impacto em `R`:

| Variável | −20% | +20% | Variação em R$ | Ordem |
|---|---|---|---|---|
| Conversão | | | | |
| Ticket | | | | |
| CPL | | | | |
| Custo variável | | | | |

A variável do topo é onde o próximo teste deve gastar energia. Em geral, em
ticket baixo, conversão domina; em ticket alto, CPL e taxa de fechamento
dominam.

## 5. Regras de decisão

- **CAC > margem (`m`)**: o canal não fecha. Antes de aumentar verba, mexa em
  ticket, conversão ou custo variável — nesta ordem de facilidade.
- **`V` acima da capacidade de entrega**: a meta exige mais gente; o gargalo é
  operação, não marketing.
- **`L` acima do alcance possível no período**: a meta é aritmeticamente
  impossível com o canal atual. Diga isso com a conta, não com opinião.
- **Ponto de equilíbrio > 70% da meta**: margem de erro pequena; trate como
  risco alto.
- **Cenário pessimista já dá lucro**: pode escalar com tranquilidade relativa.

## 6. Formato de saída

```
## Viabilidade — <oferta> — <período>

### Premissas
| Entrada | Valor | Origem |
| Ticket | R$ | usuário / oferta / [Hipótese] |

### Cenários
| Cenário | Vendas | Leads | Investimento | CAC | Margem/venda | Resultado |
| Pessimista | | | | | | |
| Provável | | | | | | |
| Otimista | | | | | | |

### Leitura
3 a 5 linhas: a meta fecha? em qual cenário? o que precisa mudar primeiro?

### Sensibilidade
Tabela ±20% com a variável decisiva no topo.

### O que derruba essa conta
Lista com 2 a 3 premissas mais frágeis e como verificar cada uma na primeira
semana (com o custo de verificar).
```

## 7. Erros que invalidam a conta

- Usar conversão de "mercado" sem dizer de onde veio.
- Esquecer custo variável (taxa de cartão, entrega, comissão, suporte).
- Somar horas de trabalho como zero.
- Projetar mês 1 com números de mês 6 (curva de aprendizado do canal).
- Confundir faturamento com lucro na conclusão.
- Arredondar para cima o cenário provável "para animar".
