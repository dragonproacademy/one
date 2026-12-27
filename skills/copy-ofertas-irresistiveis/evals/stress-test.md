# Teste de estresse

Objetivo: descobrir se a peça depende de muletas (depoimento, desconto, prazo) em vez
de mecanismo e prova. Refaça a mesma peça sob 3 restrições, uma por vez, e rode a
rubrica em cada versão.

## Restrição A — sem depoimento
Remova todos os depoimentos. A peça precisa continuar crível usando: mecanismo,
demonstração, caso narrado, número de histórico.
**Falha se:** a peça perde toda a prova → dependia de terceiros para existir.

## Restrição B — sem desconto
Mantenha o preço cheio; remova "de/por".
**Falha se:** a oferta deixa de fazer sentido sem âncora falsa → o valor não foi
construído, só comparado a um número inventado.

## Restrição C — sem prazo
Remova qualquer data limite.
**Falha se:** não sobra motivo para agir → a urgência era externa, não consequência.

## Registro

```
Versão            Rubrica   Prova (tipos)   Voz   Oferta
original          __/100    __              __    __
sem depoimento    __/100    __              __    __
sem desconto      __/100    __              __    __
sem prazo         __/100    __              __    __
```

Se a queda em qualquer versão for > 25 pontos, a peça tem dependência artificial.
Reescreva o bloco que caiu antes de publicar.

## Teste do concorrente (manual)

Pegue os 3 principais concorrentes. Cole o título da sua peça ao lado dos deles.
Se o seu título puder ser trocado pelo de qualquer um sem mentir, ele não é seu.

## Teste do cético (manual)

Dê a peça a alguém que não conhece o produto e peça que marque a primeira frase em
que ele pensou "ah, tá…". Tudo antes dessa frase funcionou; tudo depois precisa de
prova ou de corte.
