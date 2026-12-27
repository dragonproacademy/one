# Diagnóstico pós-teste

Receber números, achar **onde o dinheiro vaza** e propor **um** próximo teste.
Diagnóstico sem conta é opinião; teste sem limiar é aposta.

## 1. Entradas

Peça só o que existe:

| Etapa | Número | Observação |
|---|---|---|
| Alcance / impressões | | por peça ou período |
| Cliques / visitas | | se houver link |
| Conversas iniciadas (DM, comentário, formulário) | | |
| Leads qualificados | | quem respondeu à pergunta de contexto |
| Vendas | | quantidade e receita |
| Ticket médio | | receita / vendas |
| Investimento | | mídia + tempo (horas × valor) |
| Reembolsos / cancelamentos | | se houver |
| Meta declarada | | vendas ou receita |

Se faltar uma etapa, o vazamento é calculado com o que existe e a lacuna é
declarada — nunca preenchida por estimativa silenciosa.

## 2. Normalizar antes de comparar

- Taxa por etapa: `saída / entrada` da etapa, não sobre o alcance total.
- Mesma janela para todas as etapas (7, 14 ou 30 dias).
- Mesmo criativo/canal por linha. Misturar 3 vídeos em uma taxa esconde qual
  funcionou.
- Compare com **baseline próprio** (período anterior) ou com a meta declarada.
  Comparar com "mercado" só se a fonte for citada.

## 3. Onde vaza: converter em R$

Para cada etapa `i`:

```
perda estimada = (taxa esperada − taxa real) × volume que entrou na etapa
                 × conversão das etapas seguintes × ticket
```

Ordene do maior para o menor. Exemplo ilustrativo:

| Etapa | Esperado | Real | Entrada | Conversão seguinte | Perda |
|---|---|---|---|---|---|
| Alcance → conversa | 4% | 1,2% | 40.000 | 20% × 800 | R$ 17.920 |
| Conversa → lead | 60% | 55% | 480 | 20% × 800 | R$ 3.840 |
| Lead → venda | 25% | 22% | 264 | 800 | R$ 1.267 |

A etapa do topo recebe o próximo teste, mesmo que outra pareça "mais fácil".

## 4. Classificar o tipo de problema

| Sintoma | Leitura provável | Teste indicado |
|---|---|---|
| Pouco alcance, taxa normal | Distribuição, não oferta | Gancho/formato/horário (`ganchos.md`) |
| Muito alcance, pouca conversa | Promessa não conecta com ação | Gancho + CTA |
| Conversa alta, lead baixo | Qualificação confusa ou resposta lenta | Script de abertura (`dm-whatsapp.md`) |
| Lead alto, venda baixa | Oferta, preço ou prova | `/auditar` |
| Venda alta, reembolso alto | Entrega ou promessa exagerada | Onboarding e escopo |
| Tudo normal, volume baixo | Verba/tempo | `/numeros` antes de mexer no criativo |

## 5. Ruído: quando o número ainda não diz nada

Regra prática: erro de amostragem ≈ `1 / √n` para proporções.

| n (na etapa) | Variação esperada | Conclusão possível |
|---|---|---|
| 10 | ±32 pp | Nenhuma |
| 30 | ±18 pp | Só diferenças enormes |
| 100 | ±10 pp | Diferença de 2x já é sinal |
| 400 | ±5 pp | Diferenças finas já contam |

Abaixo de 30 por etapa, o resultado é indício, não prova. Diga isso e proponha
acumular amostra antes de decidir.

## 6. O próximo teste (um só)

```
Hipótese:      se [mudança], então [métrica] sobe de [x] para [y]
Mudança:       1 elemento, nomeado (gancho, abertura, preço, prova, CTA)
Métrica:       a da etapa que vaza, não vaidade
Limiar:        decisão declarada antes (ex.: ≥ 2x a taxa atual ou meta)
Amostra:       mínimo 30 por etapa; se não houver, prazo e verba máximos
Duração:       datas de início e fim
Custo:         R$ e horas
Se funcionar:  o que escala primeiro
Se não:        o que muda no próximo teste (não repita igual)
```

Regra de ouro: **uma variável por teste.** Duas mudanças juntas tornam o
resultado inútil — você não sabe qual funcionou.

## 7. Decisão

| Resultado | Ação |
|---|---|
| Bateu o limiar com amostra suficiente | Escalar 2x a verba/tempo e refazer a medição |
| Ficou no meio | Repetir uma vez; se repetir, tratar como neutro |
| Abaixo, com amostra suficiente | Matar a hipótese e mudar o elemento seguinte |
| Amostra insuficiente | Não decidir: acumular e voltar |

Nunca mude a oferta e o criativo na mesma rodada. Oferta muda por auditoria;
criativo muda por teste.

## 8. Formato de saída

```
## Diagnóstico — <canal/oferta> — <período> — n = <total>

### Funil real
| Etapa | Entrada | Saída | Taxa | Esperado | Perda em R$ |

### Onde vaza
1 frase com a etapa e o valor.

### Leitura
2 a 4 linhas: tipo de problema (distribuição, oferta, entrega), com a ressalva
de amostra.

### Próximo teste
O bloco do item 6, preenchido.

### O que eu não posso afirmar
Lista curta: o que os números não provam ainda.
```
