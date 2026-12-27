# Caso 3 — oferta fraca (FICTÍCIO)

> **Fictício.** Oferta e texto criados para testar a rubrica.

## Entrada

Página de venda (texto enviado):

> "Curso online de confeitaria — 40 receitas exclusivas, certificado incluso,
> acesso por 1 ano. Aprenda a fazer bolos incríveis e fature muito! Por apenas
> R$ 297. Garantia de 7 dias."

Sem depoimentos, sem prova de resultado, sem mecanismo.

## Saída esperada

### Nota por critério

| # | Critério | Peso | Nota | Justificativa |
|---|---|---|---|---|
| 1 | Resultado específico | 3 | 2 | "fature muito" é genérico; sem métrica nem prazo |
| 2 | Público nomeado | 2 | 0 | não diz para quem ("aprenda a fazer") |
| 3 | Mecanismo próprio | 3 | 0 | 40 receitas é formato, não mecanismo |
| 4 | Prova | 2 | 0 | nenhuma, nem depoimento |
| 5 | Reversão de risco | 2 | 2 | 7 dias padrão, sem processo explicado |
| 6 | Preço justificado | 2 | 0 | valor solto, sem âncora |
| 7 | Tempo até 1º resultado | 2 | 0 | não declara |
| 8 | Esforço do cliente | 2 | 0 | não diz tempo necessário |
| 9 | Objeções respondidas | 2 | 0 | nenhuma objeção tratada |
| 10 | Clareza em 5 segundos | 3 | 2 | entende o tema, não o ganho |

Soma ponderada: `6+0+0+0+4+0+0+0+0+6 = 16` de 115 possíveis.
**Nota: 16 ÷ 115 × 100 = 13,9 → 14/100** → faixa 0–49: **reconstruir**.

### Leitura em 1 parágrafo

A oferta descreve **formato** (40 receitas, certificado, 1 ano) e não resultado.
Nenhum dos quatro motores de valor está sustentado: não há resultado mensurável,
não há probabilidade (prova zero), não há prazo e o esforço não é dito. Em
ticket baixo, isso não se conserta com desconto; conserta-se com resultado
específico e uma prova mínima.

### Reconstrução (faixa < 50: três elos, não um)

Ranking por `peso × (5 − nota)`: mecanismo 15, público 10, prova 10, resultado
9, clareza 9. Os três primeiros são mecanismo, público e prova — mas prova não
se reescreve sem evidência, então o terceiro elo vai para **resultado** (9) e a
prova entra como pendência obrigatória antes de publicar.

1. **Resultado:** "em 3 semanas você monta um cardápio de 8 bolos com preço
   fechado e margem calculada — o mesmo que hoje você faz de cabeça".
2. **Público:** "confeiteira que já vende por encomenda e cobra por olhômetro".
3. **Mecanismo:** "Método da Ficha: cada bolo tem custo, tempo e preço por
   fatia na mesma ficha".

**Pendência de prova:** a versão só pode ser publicada com 2 alunas que fizeram
isso em 3 semanas (print autorizado ou número). Sem isso, a promessa de "3
semanas" é `[Hipótese]` e não pode virar texto de venda.

### Próximo passo

Uma oferta, um teste: publicar a versão reescrita para 30 pessoas do perfil
(conversa direta) e medir quantas pedem o link. Limiar: 6 de 30.

## Comparação com a versão antiga

Antes: "Sua oferta está fraca: falta prova social e um bônus. Adicione
depoimentos e uma garantia mais forte." — sem nota, sem critério, sem dizer
**qual** elo atacar primeiro, e sugerindo bônus antes de resolver o mecanismo
(o que aumentaria custo de entrega sem aumentar conversão).
