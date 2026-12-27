# Auditoria de oferta e página

Oferecer é trocar **uma mudança específica** por dinheiro com risco aceitável.
A auditoria mede isso em nota, aponta o elo mais fraco e reescreve só ele — sem
trocar a oferta inteira, sem prometer o que o usuário não entrega.

## 1. Decomposição (antes de pontuar)

Extraia da oferta, em uma linha cada:

| Peça | Pergunta |
|---|---|
| Resultado | Que mudança concreta o cliente compra? |
| Público | Quem, em que situação, com que recurso? |
| Mecanismo | Por que o seu jeito funciona onde os outros falham? Tem nome? |
| Entregáveis | O que recebe, em que formato, em quanto tempo? |
| Prova | O que existe hoje que mostra que funciona? |
| Garantia | O que acontece se não funcionar? |
| Preço | Valor, forma de pagamento, o que está sendo comparado |
| Esforço | Quanto tempo e trabalho o cliente precisa colocar |
| Urgência | Por que agora (real, não fabricada) |

Se alguma peça não existir, escreva **ausente** — é diagnóstico, não crítica.

## 2. Rubrica (nota 0–5 por critério)

Âncoras: 0 = ausente · 2 = genérico · 4 = específico e verificável · 5 =
específico + diferenciado + difícil de copiar.

| # | Critério | Peso | 0 | 2 | 4 | 5 |
|---|---|---|---|---|---|---|
| 1 | Resultado específico | 3 | não declara | "mais clientes" | métrica + prazo | + condição de elegibilidade e forma de verificar |
| 2 | Público nomeado | 2 | "todos" | "empreendedores" | "confeiteira que vende sozinha" | + situação e recurso atual |
| 3 | Mecanismo próprio | 3 | "método completo" | lista de módulos | causa nomeada + por que funciona | + por que os outros falham |
| 4 | Prova | 2 | nenhuma | depoimento vago | número com contexto | + verificável por terceiro |
| 5 | Reversão de risco | 2 | nenhuma | "satisfação garantida" | condição clara e cumprível | + prazo e processo de acionar |
| 6 | Preço justificado | 2 | preço solto | compara com concorrente | ancorado no custo do problema | + opção de entrada menor |
| 7 | Tempo até 1º resultado | 2 | não diz | "em alguns meses" | prazo declarado | + primeira entrega em 48–72h |
| 8 | Esforço do cliente | 2 | "depende de você" | "é simples" | tempo/semana declarado | + o que você faz por ele |
| 9 | Objeções respondidas | 2 | nenhuma | 1 objeção | 3 objeções no lugar certo | + objeção de preço com conta |
| 10 | Clareza em 5 segundos | 3 | não se entende | entende o tema | entende o que ganha | + entende para quem e por quanto |

**Nota final** = `Σ(peso × nota) / (5 × Σpesos) × 100`. Σpesos = 23.

| Nota | Leitura | Ação |
|---|---|---|
| 0–49 | Reconstruir | Não anuncie: reescreva os 3 critérios de maior `peso × (5 − nota)` na mesma página |
| 50–69 | Corrigir 1 elo | Reescreva só o critério de maior `peso × (5 − nota)` |
| 70–84 | Testar | Rode teste pequeno; meça, não redesenhe |
| 85–100 | Proteger | Varie gancho e canal, não a oferta |

Por que três elos abaixo de 50: com nota tão baixa, reescrever um só deixa a
página incoerente (um mecanismo nomeado num texto que ainda não diz para quem
é). Acima de 50, um elo basta e evita trocar o que já funciona.

## 3. Equação de valor (diagnóstico dos quatro motores)

```
Valor percebido = (resultado desejado × probabilidade percebida)
                  ÷ (tempo de espera × esforço e sacrifício)
```

Ao pontuar, diga qual motor está fraco e como mover **sem baixar preço**:

| Motor fraco | Sinal na página | Alavanca |
|---|---|---|
| Resultado | fala de formato ("12 aulas") e não de mudança | Reescrever em resultado + prazo |
| Probabilidade | "funciona pra mim?" nos comentários | Prova de caso parecido, garantia condicional, teste pequeno |
| Tempo | "quanto tempo até…" | Primeira entrega rápida, acesso imediato, sessão inicial |
| Esforço | "não tenho tempo" | Fazer por ele, template pronto, checklist, redução de etapas |

Preço é a última alavanca, não a primeira: baixar preço aumenta volume e
diminui margem; mover probabilidade e esforço aumenta as duas.

## 4. Garantia (só o que dá para cumprir)

| Tipo | Formulação | Quando usar | Risco |
|---|---|---|---|
| Incondicional | "7 dias, devolve sem perguntar" | Ticket baixo, entrega digital | Abuso em ticket alto |
| Condicional por resultado | "se não [resultado mensurável] seguindo os 3 passos, devolvo" | Resultado verificável | Precisa de critério claro |
| Por esforço | "se você fizer X e não tiver Y, refaço com você" | Serviço com acompanhamento | Custo de tempo |
| Anti-garantia | "não devolvo: é para quem já decidiu" | Público experiente | Exige prova forte |

Nunca prometa garantia que dependa de fator fora do seu controle (mercado,
algoritmo, terceiros). Garantia impossível vira passivo, não conversão.

## 5. Construir ou refazer a oferta (5 passos)

1. **Resultado:** 1 frase com métrica e prazo, no vocabulário do cliente
   (`comentarios.md`).
2. **Problemas:** liste cada obstáculo entre a pessoa e o resultado — antes,
   durante e depois da compra. Quanto mais detalhe, melhor.
3. **Soluções:** para cada problema, 3 formas de resolver (individual, grupo,
   ferramenta). Escolha uma por problema.
4. **Entregáveis:** transforme as soluções em itens nomeados, com formato e
   tempo. Cada entregável precisa matar um problema listado.
5. **Embalagem:** nome do mecanismo, garantia, preço ancorado, urgência real e
   prova.

Bônus só entra se responder a uma objeção específica ("não sei cobrar" →
tabela de preços pronta). Bônus decorativo dilui a oferta e aumenta a entrega.

## 6. Reescrever o elo mais fraco (procedimento)

1. Escolha **um** critério: maior `peso × (5 − nota)`.
2. Mostre o texto atual e o problema em 1 frase.
3. Reescreva em até 3 versões, cada uma atacando um motor diferente.
4. Marque o que precisa ser verdade para a versão funcionar (prova, número,
   garantia) — se não existir, a versão não pode ser usada.
5. Entregue antes/depois lado a lado.

Exemplo (ilustrativo):

```
Antes: "Curso completo de confeitaria com 40 receitas e certificado."
Problema: descreve formato, não resultado; sem prazo, sem prova (critérios 1 e 3).
Depois (A): "Em 3 semanas você monta um cardápio de 8 bolos que vendem sozinhos,
com preço fechado e ficha técnica — mesmo que hoje você venda só por encomenda
avulsa."
O que precisa ser verdade: você tem aluno que fez isso em 3 semanas.
```

## 7. As 5 objeções que a página precisa responder

Onde elas aparecem e onde devem ser respondidas:

| Objeção | Onde surge | Onde responder |
|---|---|---|
| "É caro" | comentário e DM | perto do preço, com conta do custo do problema |
| "Não tenho tempo" | primeiro contato | no bloco de esforço, com tempo/semana |
| "Funciona pro meu caso?" | antes de comprar | prova de caso parecido |
| "Já tentei e não deu" | público experiente | mecanismo + por que o anterior falhou |
| "E se eu não gostar?" | checkout | garantia com processo claro |

## 8. Anti-padrões

- Prova emprestada ("fulano famoso usa") sem relação com o público.
- Escassez sem controle real de vagas.
- Preço escondido ("chama no direct") em oferta de ticket baixo: mata conversão.
- Resultado que depende do cliente, prometido como garantia.
- Mais de um mecanismo: dois "porquês" na mesma oferta confundem.
- Página que fala do professor antes de falar do problema do cliente.
