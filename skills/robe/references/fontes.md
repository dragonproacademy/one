# Fontes, cobertura e conflitos

Este arquivo registra **de onde vem cada método** da ROBE, **o quanto de cada
obra foi lido** e **onde os autores se contradizem**. Serve para: (a) não
atribuir invenção a livro que não foi aberto; (b) resolver conflito com regra
declarada, em vez de escolher no gosto.

## 1. Cobertura real da leitura

Extraí o texto dos arquivos e li por seção. Nenhum arquivo ficou ilegível; dois
foram lidos só em parte — está dito abaixo.

| # | Obra | Arquivo | Extensão lida | Estado |
|---|---|---|---|---|
| 1 | *Start at the End* — Dave Lavinsky | PDF, 210 p. | Cap. 1 (visões, cliente, investidor), cap. 4 (KPI e painel) e cap. 5 (ativos, Gantt) | **Parcial** (~25%): cap. 2–3, 6–9 não lidos |
| 2 | *Roube como um artista* — Austin Kleon | PDF, 135 p. | "Roube como um artista", genealógica, cópia/plágio, emulação, "use as mãos" | **Parcial** (~45%), mas o núcleo do método foi lido |
| 3 | *$100M Offers — Vol. 1* | PDF, 205 p. + EPUB (ed. 2021) | Equação de valor, oferta irresistível (problemas→soluções→entrega), garantias, escassez/urgência, bônus, preço | **Parcial** (~30%). PDF e EPUB são o **mesmo livro** em edições diferentes: contam como uma fonte |
| 4 | *Gap Selling* — Keenan | PDF, 215 p. | Estado atual (fatos, problemas, impacto, causa raiz, emoção), estado futuro, definição de lacuna, discovery | **Parcial** (~25%): partes de fechamento e objeções não lidas |
| 5 | *The Mom Test* — Rob Fitzpatrick | PDF, 122 p. | Cap. 1, 2 e 4 (as três regras, dados ruins, conversa casual); cap. 3, 5–8 por amostragem | **Parcial** (~45%) |
| 6 | *Million Dollar Weekend* — Noah Kagan | EPUB, 34 seções | Estrutura dos 3 dias, validação por pré-venda, achas de clientes, follow-up | **Parcial** (~30%) |
| 7 | *When Coffee and Kale Compete* — Alan Klement | EPUB, 93 seções | Jobs to be done, "progress-making", quatro forças (empurrão, atração, ansiedade, hábito), troca | **Parcial** (~20%) — a menor cobertura; usei só o núcleo conceitual |

Consequência prática: nada aqui é resumo fiel de livro inteiro. É **extração de
método** para uso operacional. Se o usuário precisar de citação literal, página
ou posição do autor, a ROBE deve dizer que não tem e não inventar.

## 2. O que cada obra acrescenta

### 1. Lavinsky — planejar de trás para frente
- **Acrescenta:** a disciplina de partir do resultado final (visão de 1–5 anos,
  depois 10 anos) e **decompor** em métricas financeiras → ativos do negócio →
  projetos → tarefas com responsável e data.
- **Uso na ROBE:** `/numeros` (decomposição da meta) e `/pos-teste` (comparar
  KPI com base de comparação: mês anterior, projeção do mês, mesmo período do
  ano anterior). A ideia de que **número sem base de comparação não informa**
  vem daqui e corrigiu um furo da versão anterior.

### 2. Kleon — roubar estrutura, não superfície
- **Acrescenta:** "copiar é engenharia reversa; plágio é fazer o trabalho do
  outro passar por seu"; copiar de **um** é plágio, copiar de **muitos** é
  pesquisa; copie o **pensamento** por trás do estilo, não o estilo; a
  imitação vira emulação pelas falhas de cópia.
- **Uso na ROBE:** a regra 2+1 do raio-X e o limite ético (adaptar estrutura,
  nunca texto, marca ou identidade). É a base do `/remix` não virar cópia.

### 3. Hormozi — a oferta como engenharia de valor
- **Acrescenta:** valor = (resultado × probabilidade percebida) ÷ (tempo ×
  esforço); construir oferta por problemas → soluções → entregáveis → embalagem;
  tipos de garantia; escassez e urgência reais; bônus que resolve objeção.
- **Uso na ROBE:** `oferta.md` (rubrica, equação de valor, garantia,
  reconstrução em 5 passos) e `/auditar`.

### 4. Keenan — a lacuna como motor da venda
- **Acrescenta:** vender é fazer o cliente ver a distância entre estado atual e
  futuro; estado atual tem fatos, problemas, **impacto** e causa raiz; sem
  impacto mensurado, não há prioridade de compra; discovery em vez de
  apresentação.
- **Uso na ROBE:** `dm-whatsapp.md` (qualificação por passado concreto e
  impacto), `comentarios.md` (dor → impacto), `oferta.md` (custo do problema).

### 5. Fitzpatrick — separar opinião de evidência
- **Acrescenta:** as três regras (falar de vida delas, não da sua ideia; pedir
  fatos do passado, não opiniões sobre o futuro; pedir compromisso real);
  elogio, hipotético e promessa futura são **dados ruins**; conversa casual
  rende mais que entrevista formal.
- **Uso na ROBE:** as regras `[Visto]/[Inferido]/[Hipótese]`, o filtro de
  comentários em `comentarios.md` e a exigência de pré-venda paga em `numeros.md`.

### 6. Kagan — velocidade até a primeira venda
- **Acrescenta:** validar por **pré-venda** e não por opinião; prazo curto
  (dias, não meses); pedir o dinheiro explicitamente; metas de rejeição;
  experimentos pequenos e repetidos.
- **Uso na ROBE:** o "primeiro teste" de `/pos-teste` e a fase 4 (produzir a
  peça que já pode vender), além do critério de primeira venda com pagamento.

### 7. Klement — a compra como progresso
- **Acrescenta:** o cliente "contrata" uma solução para progredir numa situação;
  quatro forças decidem a troca (empurrão da situação, atração do novo,
  ansiedade, hábito); funcionalidade não é progresso.
- **Uso na ROBE:** `comentarios.md` (classificar objeção por força) e
  `oferta.md` (entregável que não muda progresso é bônus decorativo).

## 3. Conflitos entre as fontes (e a escolha)

| # | Conflito | Lado A | Lado B | Escolha da ROBE | Por quê |
|---|---|---|---|---|---|
| 1 | Como validar rápido | Kagan: pré-vender em 48h para conhecidos | Fitzpatrick: amigos e família dão dados ruins; não pergunte, observe compromisso | Aceitar o teste de Kagan **só quando há dinheiro**: pré-venda paga = `[Visto]`; "eu compraria" = `[Hipótese]` | Os dois concordam no critério (compromisso), divergem no método. Dinheiro resolve |
| 2 | Preço | Hormozi: cobrar alto, nunca descontar | Kagan: começar barato para validar; Klement: ansiedade é concorrente | Preço alto com **risco reduzido** (garantia, piloto pago pequeno), não com desconto | Desconto ataca sintoma; garantia e escopo atacam a ansiedade sem destruir margem |
| 3 | Ritmo da venda | Keenan: discovery longo, diagnóstico antes de oferta | Kagan: perguntar e vender na mesma conversa | Regra por ticket: acima de ~R$ 2.000, discovery; abaixo, 2 perguntas e oferta | O custo do discovery não se paga em ticket baixo |
| 4 | Planejamento | Lavinsky: planejar de trás para frente | Kagan: agir agora, planejar depois | Kagan para a **primeira transação**; Lavinsky para o plano **após** validação | Plano longo antes da primeira venda adia o único dado que importa |
| 5 | Originalidade | Kleon: copiar de muitos é pesquisa | Regra da skill: não copiar identidade | Copiar **estrutura e lógica** de 3+ fontes; nunca texto, marca, visual ou bordão | Recombinação de estrutura gera originalidade; cópia de superfície gera plágio |
| 6 | O que vender | Hormozi: empilhar entregáveis e bônus | Klement: só o que gera progresso | Cada entregável precisa matar um obstáculo nomeado; bônus sem obstáculo sai | Empilhamento sem mapa vira custo de entrega e dilui a oferta |
| 7 | Duplicidade | PDF "$100M Offers Vol. 1" e EPUB 2021 | — | Tratar como uma fonte | Mesmo autor, mesma obra, edições diferentes |

## 4. O que é síntese, não livro

Estes blocos foram construídos para a ROBE combinando as fontes. Não atribua a
um autor específico:

- Taxonomia de ganchos (MEC/PRO/CON/INI/CUS/DEM/TRI/IDN/CUR/SOC) — síntese de
  Kleon (estrutura), Hormozi (promessa e valor) e observação de formatos.
- Estruturas de 15/30/60s e contagem de palavras — síntese operacional.
- Rubrica 0–100 de oferta — operacionalização da equação de valor e do gap.
- Calculadora com cenários e sensibilidade — operacionalização de Lavinsky.
- Apuração de vazamento em R$ por etapa — operacionalização de Kagan + métricas.
- Protocolo de mineração de comentários — Mom Test aplicado a texto público.

## 5. Limite de uso

As obras são material de estudo. A ROBE extrai método, escreve com palavras
próprias e não reproduz trechos longos. Nenhum texto de terceiro deve ser
publicado como conteúdo do usuário.
