# Evals

Três camadas, todas rodáveis sem chave de modelo.

## 1. Rubrica determinística — `run_eval.py`

Mede uma peça pronta em 7 dimensões (100 pontos, limiar 70):

| Dimensão | Peso | O que mede |
|---|---|---|
| Estrutura | 25 | título, lead, mecanismo, entregáveis, prova, garantia, preço, CTA, P.S. |
| Prova | 15 | quantos dos 11 tipos de prova aparecem (mín. 5) |
| Especificidade | 10 | densidade de números/prazos/medidas |
| Voz | 20 | média de palavras por frase, maior frase, lista negra |
| Oferta | 15 | resultado, mecanismo, entregáveis, bônus, garantia, preço, escassez |
| Integridade | 10 | claims proibidos (cura, renda garantida, sem risco…) |
| Clareza | 5 | tamanho de parágrafo, uso de 2ª pessoa |

```bash
python3 evals/run_eval.py --suite                     # forte vs. fraco
python3 evals/run_eval.py peca.md                     # uma peça
python3 evals/run_eval.py peca.md --json              # saída para CI
```

Resultado de referência (executado em 04/12/2026):

```
exemplo-ouro.md     97/100  APROVADO
baseline-fraco.md   39/100  REPROVADO
delta 58 — separação OK
```

O que a rubrica **não** mede: verdade das provas (só o lastro documental resolve) e
qualidade da estratégia (estágio de consciência correto). Para isso, camada 2.

## 2. Casos de julgamento — `casos.jsonl`

8 briefings com dificuldade, comportamento esperado e **pegadinha**. Cada caso
existe para pegar um erro específico (compliance, sofisticação, escassez falsa,
diagnóstico sem reescrita, B2B, cético queimado).

Rodar com modelo exige chave no ambiente. O comando é um único passo por caso:

```bash
python3 evals/run_judge.py --caso caso-03 --model gpt-4o
```

Sem `OPENAI_API_KEY` o script sai com código 3 e a mensagem do que falta — não
inventa resultado. O judge pontua a resposta do modelo em: estágio correto,
mecanismo coerente, prova usada, ausência de claims proibidos, e se marcou
`[FALTA]` quando o briefing não dava o dado.

## 3. Teste de estresse manual — `stress-test.md`

Refazer a peça em 3 restrições (sem depoimento, sem desconto, sem prazo) e comparar
com a rubrica. Serve para achar dependência artificial de prova/urgência.
