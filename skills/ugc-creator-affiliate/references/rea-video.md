# REA Video — desmontar a referência antes de refazer

Fonte oficial: https://github.com/JuneYaooo/rea-video (Apache 2.0). Instalar sempre da fonte, na máquina do usuário, com aprovação dele. Nunca embutir o código em pacote pago; esta referência só ensina quando e como usar.

## Para que serve, em palavra simples

Entra um vídeo que já funcionou. Sai a receita dele, cena por cena:

- cada cena foi filmada, gerada por IA, feita em código/template, avatar, 3D ou gravação de tela;
- onde estão os cortes, quanto dura cada cena e se o corte bate no ritmo;
- legenda e texto na tela: quando entra, quando sai, cor e estilo (exporta SRT/ASS);
- áudio: voz humana ou IA, música e BPM, onde cada efeito sonoro cai;
- prompt reverso de cada cena de IA e plano de remake para o modelo que o usuário usa;
- o que o usuário precisa fornecer: foto do produto, print, gravação de tela.

Saídas: relatório legível (HTML/PDF) para a pessoa e `VIDEO.md` em camadas para o agente ler só o que precisa, gastando menos token.

## Onde entra no nosso sistema

Ordem do dinheiro: referência que vende → **REA desmonta** → ficha de replicação → board completa do personagem → roteiro reescrito → gerar (Popost ou rota direta) → postar → medir 48h.

O REA não substitui board, roteiro nem prova. Ele responde "como esse vídeo foi feito e como refaço a estrutura". Personagem continua travado pelo board, voz travada, capa, rótulo de IA e disclaimer em saúde continuam valendo.

## Quando usar

- Referência forte e a dúvida é a estrutura: quantas cenas, onde o produto aparece, como a legenda segura atenção.
- Vídeo misto (personagem IA + tela + texto animado) e não dá para saber o que gerar e o que gravar.
- Antes de gastar geração: saber se a cena é filmável no celular, gerável por IA ou só código, evita queimar crédito na rota errada.
- Conferir se um vídeo é IA ou filmado antes de modelar.

Quando não usar: referência simples de uma cena só que a ficha manual já resolve; vídeo sem direito de uso da estrutura com marca/rosto alheio — modela beat e timing, nunca copia roteiro, rosto, marca ou áudio.

## Custo e limites, ditos antes

- Precisa ffmpeg e Python 3.10+ na máquina do usuário.
- Sem modelo de visão já roda com as ferramentas locais. Com modelo de visão (ex.: Gemini) a leitura filmado x IA melhora e entra prompt reverso por cena — isso usa chave e pode custar; chave só em ambiente seguro, nunca no chat, custo aprovado antes.
- Relatório sai em chinês ou inglês; traduzir o resumo para o usuário em português simples.
- Vídeo baixado de plataforma vem recomprimido e perde evidência; arquivo original lê melhor. Conclusão incerta se escreve "a confirmar", nunca chuta.
- Números de precisão do projeto são do próprio projeto; tratar como referência, não garantia.

## Entrega mínima depois de rodar

1. Resumo em 5 linhas: estrutura, gancho, onde o produto aparece, ritmo, CTA.
2. Ficha de replicação preenchida a partir do relatório.
3. Plano de remake cena a cena: o que gerar, o que gravar, o que é código/texto, com o board do personagem.
4. O que falta do usuário: foto do produto, print, tela, aprovação de custo.
