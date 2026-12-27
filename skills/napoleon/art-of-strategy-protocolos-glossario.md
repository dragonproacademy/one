# The Art of Strategy — protocolos, fórmulas e glossário (síntese original)

Companheiro operacional de Dixit & Nalebuff (2008). Páginas são do PDF de origem. Use para montar e resolver um jogo concreto; o mapa de capítulos fica em `art-of-strategy-mapa-capitulos.md`.

## 1. Montar o jogo (antes de qualquer jogada)
Responda por escrito, nesta ordem:
1. **Jogadores:** quem decide de fato? Inclua quem pode vetar, punir ou entrar depois. Plateia e regulador também jogam se reagem.
2. **Estratégias:** o que cada um pode fazer, incluindo não fazer, sair, esperar e mudar as regras.
3. **Payoffs:** o que cada um ganha/perde em cada combinação — dinheiro, tempo, reputação, justiça, vingança. Payoff é o que a pessoa valoriza, não o que você acha que ela deveria valorizar.
4. **Ordem e informação:** simultâneo ou sequencial? Quem sabe o quê, e quem sabe que o outro sabe (conhecimento comum)?
5. **Repetição:** joga uma vez ou de novo? Com quem, e o futuro vale quanto (desconto)?
6. **Regras mutáveis:** dá para mudar o jogo (compromisso, contrato, pauta, leilão, menu) em vez de só jogar nele?

Erro clássico: resolver o jogo errado com precisão. Se um payoff relevante falta, o equilíbrio calculado é ficção.

## 2. Resolver
- **Sequencial, informação perfeita:** indução para trás. No último nó, escolha a melhor ação de quem joga; dobre a árvore para frente. Regra: olhe para frente, raciocine para trás (cap. 2).
- **Simultâneo:** ache a melhor resposta de cada jogador a cada jogada dos outros. Equilíbrio de Nash = cruzamento de melhores respostas (cap. 4).
- **Dominância primeiro:** estratégia dominante ganha contra tudo — jogue. Estratégia dominada perde contra alguma alternativa em todo cenário — elimine e repita; o jogo encolhe (epílogo Parte I, pp. 130–131).
- **Vários equilíbrios:** o problema vira coordenação. Ponto focal, convenção, comunicação, compromisso de um lado ou histórico escolhem o equilíbrio (caps. 4 e 9).
- **Nenhum equilíbrio puro:** misture (seção 4).
- **Equilíbrio ruim (dilema do prisioneiro):** não adianta exortar; mude repetição, payoffs, informação ou regras (seção 5).

## 3. Dilema do prisioneiro — diagnóstico rápido
Há dilema quando: trair paga mais que cooperar faça o outro o que fizer, mas os dois traindo pagam menos que os dois cooperando. Alavancas, em ordem de força prática:
1. Repetir com futuro valioso e memória (tit for tat: coopere primeiro, copie a jogada anterior, perdoe depois de punir).
2. Tornar a traição observável rápido e atribuível.
3. Contrato, multa, garantia, caução — mudar o payoff de trair.
4. Fatiar em passos pequenos: cada traição rouba pouco.
5. Reputação pública e terceiros que punem.
6. Reduzir o grupo ou criar regra de acesso (tragédia dos comuns, cap. 3).
7. Comunicação só ajuda se mudar expectativa ou compromisso; conversa barata sozinha não muda payoff.

## 4. Estratégia mista (cap. 5)
Use quando previsibilidade é explorável (pênalti, preço promocional, fiscalização, blefe).
- Suas probabilidades são escolhidas para deixar o **outro** indiferente entre as respostas dele. É o payoff dele que fixa sua mistura.
- Em jogo simétrico de soma zero, o valor do jogo tende a se igualar dos dois lados.
- Misture de verdade: dispositivo aleatório ou regra pré-comprometida. Humano "aleatório" vaza padrão.
- Misturar não é ser errático sem conta: fora das probabilidades certas, o outro explora o desvio.

## 5. Movimentos estratégicos e credibilidade (caps. 6–7)
Classifique antes de anunciar:
- **Compromisso incondicional:** fixa sua ação futura (capacidade instalada, preço publicado).
- **Ameaça:** "se você fizer X, eu faço Y que te machuca". **Promessa:** "se fizer X, faço Y que te beneficia".
- **Aviso/garantia:** só informa sobre o que já aconteceria; não muda payoff, muda crença.
- **Dissuasão** impede; **compulsão** força. Compulsão é mais difícil: exige prazo, ação visível do outro e ameaça que continua de pé até ele ceder.

Teste de credibilidade: depois que o outro desobedecer, cumprir ainda é seu melhor movimento? Se não, a ameaça é blefe. Oito formas de torná-la verdade (cap. 7): contrato com penalidade, reputação em jogo, cortar comunicação, queimar pontes, delegar ao acaso ou a terceiro, passos pequenos, equipe que trava o recuo, agente mandatado com incentivo próprio. Contra o movimento do outro: ofereça saída honrosa, fatie a exigência, aumente o custo de ele cumprir, ou torne o compromisso dele irrelevante mudando o jogo.
- Clareza: condição, consequência e prazo explícitos. Certeza: probabilidade de cumprir alta e visível. Ameaça grande demais perde credibilidade ou encurrala o outro a lutar.

## 6. Informação (cap. 8)
- **Seleção adversa:** quem conhece o próprio tipo entra/sai conforme o preço médio; qualidade média cai, preço cai, os bons saem (limões).
- **Sinalização:** o lado informado paga custo que vale para o tipo bom e não vale para o ruim (garantia longa, diploma difícil, anúncio caro, caução). Se custa igual para todos, não separa.
- **Triagem (screening):** o lado desinformado oferece menu; cada tipo se revela na escolha (versões básica/premium, franquia alta/baixa, prazo x preço). Desenhe o menu para que imitar o outro tipo não compense.
- **Interpretar:** pergunte sempre "quem aceitaria essa aposta/oferta, sabendo o que sabe?" Aceitação é informação (envelope do outro, cap. 14).
- **Revelar:** revelar informação muda o jogo a seu favor quando compromete, coordena ou assusta; esconder vale quando a revelação só entrega alvo.

## 7. Leilões e concursos (cap. 10)
- **Vickrey / segundo preço:** lance seu valor verdadeiro; é estratégia dominante.
- **Primeiro preço selado / holandês:** lance abaixo do valor; sombreie mais quanto menos concorrentes e maior a incerteza.
- **Inglês ascendente:** fique até seu valor; em valor comum, revise para baixo conforme os outros desistem.
- **Valor comum:** maldição do vencedor — condicione a estimativa a ter vencido; lance como se já tivesse ganho contra os mais otimistas.
- **Quem desenha o leilão** escolhe regras para receita, eficiência ou velocidade; equivalência de receita só vale sob condições ideais (valores privados independentes, neutros a risco, sem conluio).
- **Guerra de desgaste / preempção:** custo de esperar e compromisso de ir até o fim decidem; entrar cedo e forte pode encerrar o concurso — ou virar o dólar leiloado do cap. 14.

## 8. Negociação (cap. 11)
1. Meça a **torta**: valor do acordo menos soma dos valores sem acordo (alternativas de cada lado). Só a torta está em disputa; o resto já é de cada um.
2. Melhorar sua alternativa sem acordo vale mais que argumentar melhor.
3. Impaciência é fraqueza mensurável: quem desconta mais o futuro cede mais (Rubinstein). Prazo seu conhecido pelo outro é arma dele.
4. Muitos temas: troque o que custa pouco para você e vale muito para ele. Um tema só (preço) é o pior desenho.
5. Greve/brinkmanship: ameace com custo real e controlado; greve virtual (aposta) separa o sinal do prejuízo.
6. Fechamento: compromisso crível de última oferta só funciona se recuar custar de verdade.

## 9. Votação e pauta (cap. 12)
- Voto útil é racional quando o favorito não tem chance; sistema define o incentivo.
- Quem monta a pauta e a ordem das votações pode decidir o resultado entre alternativas com maioria cíclica (Condorcet/Arrow).
- Plataforma converge ao eleitor mediano quando o voto é por um tema só.
- Poder real = probabilidade de seu voto criar/quebrar empate, não o título do cargo.

## 10. Incentivos e contratos (cap. 13)
Desenhe com duas restrições ao mesmo tempo:
- **Participação:** aceitar o contrato paga pelo menos a alternativa da pessoa.
- **Compatibilidade de incentivo:** fazer o comportamento desejado paga mais que desviar, dado o contrato.
Regras práticas: pague por resultado só até onde o resultado mede esforço (ruído pede parte fixa); métrica única distorce o resto (qualidade, longo prazo, equipe); prêmio relativo filtra sorte comum, mas sabota colaboração; esquema simples que a pessoa entende vale mais que ótimo incompreensível; revise quando o jogo muda, porque o contrato antigo vira o novo dilema.

## 11. Glossário mínimo
- **Estratégia:** plano completo de ação para cada situação possível, não uma jogada isolada.
- **Payoff:** valor do resultado para quem decide, na moeda que ele valoriza.
- **Estratégia dominante/dominada:** melhor contra tudo / nunca melhor que outra.
- **Equilíbrio de Nash:** ninguém ganha desviando sozinho.
- **Ponto focal:** equilíbrio que todos esperam porque é saliente, sem combinar.
- **Tit for tat:** cooperar primeiro e copiar a jogada anterior do outro.
- **Compromisso crível:** promessa/ameaça que continua ótima de cumprir na hora H.
- **Seleção adversa / risco moral:** tipo escondido antes do contrato / esforço escondido depois.
- **Sinalização / triagem:** informado se revela pagando custo / desinformado desenha menu que revela.
- **Maldição do vencedor:** vencer leilão de valor comum indica estimativa otimista demais.
- **Torta da negociação:** ganho conjunto do acordo sobre o desacordo.
- **Conhecimento comum:** todos sabem, todos sabem que todos sabem, e assim por diante.

## 12. Exercícios do livro
Dez "Trip to the Gym" com respostas nas pp. 390–399 do PDF (texto integral local): 1 raciocínio para trás, 2–3 equilíbrio, 4 movimento estratégico, 5 triagem de preço, 6 Vickrey, 7–8 leilões, 9–10 incentivos. Use como treino antes de aplicar em dinheiro real.
