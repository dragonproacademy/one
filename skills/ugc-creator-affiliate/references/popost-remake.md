# Popost — remake de formato viral (ferramenta externa)

Referência verificada em 2026-12-28: https://github.com/PopostAI/popost
(12,3 mil stars, 780 forks na data). Skill/CLI que transforma link de vídeo ou
post de imagem (TikTok, Instagram, YouTube e +10 plataformas) em projeto
editável de remake: mesmo gancho, estrutura, ritmo e movimento da referência,
com teu personagem, produto ou tema. 200+ templates. Projeto continua editável
(texto, camadas, legenda, timeline) sem gerar de novo.

## Onde entra nesta skill

É a rota de **produção do remake** depois da ficha de replicação (passo 1):
a ficha diz o que copiar da estrutura; o Popost executa o remake editável.
Não substitui board de consistência nem roteiro: personagem continua travado
pelo board JSON + foto de referência em toda geração (identidade, figurino,
cenário, voz, regras de realismo e o que evitar; rosto mudou, regenera).
Em série, rotacionar um pouco a roupa e detalhes do fundo a cada vídeo pra
parecer gravado em dias diferentes — foco é parecer pessoa real postando de
casa, não estúdio repetido. Crachá/identidade do personagem sempre igual e limpo em toda geração.
Roteiro continua reescrito (beats e timing, nunca palavra por
palavra).

Use quando:
- referência é vídeo viral de apresentador IA, motion design, explainer,
  promo de produto, anúncio criativo ou vídeo shoppable;
- referência é carrossel/post de imagem (TikTok Shop, Instagram) e o cliente
  quer a mesma estrutura com copy e visual próprios;
- precisa variar texto/legenda/camada depois sem regenerar o vídeo inteiro.

Não use para: copiar roteiro, rosto, marca ou material pago de terceiro;
prometer resultado; gerar apresentador sem custo aprovado (ver Custos).

## Instalação (na máquina do usuário, pelo repo oficial)

Requer Node.js ^20.19 ou >=22.12; vídeo também pede FFmpeg e Chrome/Chromium.

```bash
npm install -g popost && popost install
```

O instalador procura os agentes da máquina (Codex, Claude Code, Cursor,
OpenCode, Antigravity, Hermes etc.); sem reconhecer nenhum, instala em
`~/.agents/skills`. Para pasta específica: `popost install --dir <pasta>`.

Atenção: a instalação npm padrão **se auto-atualiza em background**
(patch/minor). Para desligar: `POPOST_NO_AUTO_UPDATE=1`. Atualizar manual:
`popost update`. Avise o usuário antes de instalar na máquina dele.

## Brief de remake (formato que funciona)

```
Vídeo de referência: LINK
Use o Popost para refazer este vídeo viral seguindo estilo, estrutura e gancho.
Meu conteúdo: PERSONAGEM (board) + PRODUTO + OFERTA + CTA
Idioma: pt-BR | Duração: igual à referência ou X segundos
```

Regras do brief:
1. Troque personagem/produto/tema; mantenha gancho, planos e ritmo.
2. Roteiro reescrito para o produto do cliente — nunca o texto da referência.
3. Foto do produto entra como asset; embalagem legível.
4. Peça só os primeiros 20-30s quando for teste; versão cheia depois do número.

## Custos (dizer antes de gerar)

- Popost em si: grátis rodando local.
- Motion design/explainer sem modelo de vídeo: custo de produção ~zero.
- Apresentador IA / geração de imagem, vídeo e voz: modelo pago — hospedado
  pelo Popost (conta/créditos popost.ai) ou chave própria do usuário.
  Chave só em ambiente/tela segura, nunca no chat.
- Conta Popost só é necessária para parsing hospedado, modelos hospedados,
  inspirações salvas e sync; edição/exportação local funciona sem conta.

## Licença (trava de distribuição)

Popost License = Apache 2.0 com termos adicionais (verificado 2026-12-28):
- Uso interno/comercial próprio e trabalho para clientes: permitido.
- Saída (vídeos, posts, HTML) é do usuário, uso comercial livre.
- **Redistribuir o software com ganho comercial, ou oferecer como serviço
  hospedado/SaaS para terceiros, exige permissão escrita da CLIPCAT AI LTD.**
- Por isso esta skill só referencia e ensina a instalar pelo repo oficial;
  o código do Popost NÃO vai dentro de pacote pago. Quem usa, instala direto
  da fonte.
- Direitos sobre o material de referência são responsabilidade do usuário;
  modelos/serviços de terceiros têm termos próprios.

## Conferência do remake

Mesmos critérios do passo 5 da skill, mais:
- [ ] Estrutura/gancho da referência, conteúdo 100% do cliente.
- [ ] Personagem bate com o board; produto legível; 9:16 correto.
- [ ] Texto/legenda editáveis conferidos no editor antes de exportar.
- [ ] Custo do modelo dito e aprovado antes da geração paga.
- [ ] Rótulo de IA marcado na publicação.

## Voz casa com a imagem (Alex, 2026-12-28)
A voz nasce da imagem do personagem: etnia, idade, região e jeito casam com o rosto. Japonês idoso pede voz idosa neutra com leve cadência de descendente, nunca sotaque marcado de outra região. Modelo famosa não ganha voz nordestina; japonês com voz de italiano não faz sentido. Antes de travar voz de biblioteca, ler a descrição dela (sotaque/região) e testar 1 linha. Personagem tem a voz dele.

## Regras completas do personagem (Alex, 2026-12-28)

### Board completo — pacote de consistência
Personagem de série nasce com pacote fechado, usado em TODA geração:
1. **Foto de referência** do personagem (identidade).
2. **Board JSON** (`personagem.json`): idade, etnia, cabelo, óculos, pele, corpo inteiro (altura, postura, mãos), figurino fixo + variações, cenário/casa fixa (cômodos), câmera 9:16, voz travada, expressões, regras de realismo e lista do que evitar (pele de cera, filtro de beleza, dedos extras, fundo derretendo).
3. **Folha de corpo inteiro**: frente, 3/4 falando, costas, close do rosto.
4. **Folha de expressões**: sorrindo, explicando, surpreso, provando/aprovando, alertando, rindo — mesmo rosto em todas.
5. **Folha da casa**: cozinha, sala, varanda fixas; só luz e objetos pequenos variam.

Rosto mudou entre gerações = regenera. Nunca mistura dois boards no mesmo prompt.

### Parecer pessoa real postando
- Em série, **rotacionar um pouco a roupa a cada vídeo** (6 variações no board) e detalhes do fundo/luz, pra parecer gravado em dias diferentes. Foco: pessoa real postando de casa, não estúdio repetido.
- Rosto, cabelo e óculos **nunca** mudam.
- **Crachá/identidade sempre igual e limpo**: se o personagem tem crachá, foto, nome e logo são os mesmos em toda geração, sem variar nem sujar. Crachá em branco foi regra do personagem médico específico, não regra geral.
- Modelo do cliente é a modelo: produto novo entra nela, nunca trocar pela modelo da foto do produto. Cor do produto muda conforme o cliente mandar (ex.: peça bege vira branca).

### Voz travada — sincronização de áudio
Erro que mata o vídeo: cada take inventa uma voz. Regra:
1. **Uma voz só pra série inteira**, modelo de voz travado no board (`voz_travada`: modelo, reference_id, cadência).
2. Gerar o áudio de **todas as linhas com o mesmo modelo/voz** antes de montar; nunca deixar o gerador de vídeo inventar voz por take.
3. Takes gerados com a boca se movendo no ritmo da linha; voz travada entra por cima na montagem.
4. **Legenda entra na montagem**, nunca queimada da fala antiga do take.
5. Conferir boca x fala take a take; dessincronizou, remonta — não entrega.
6. Rota testada: Fish Audio S3 Pro via OpenRouter (`fish-audio/s3-pro:free`, POST /api/v1/audio/speech, voz = reference_id de biblioteca Fish; "default" falha). Chave só em tela segura/cofre, nunca no chat.
7. Nunca clonar voz identificável de pessoa real famosa pro personagem fictício; trava-se estilo e cadência, não a pessoa.

### Capa e publicação
- Todo vídeo de série sai com **capa**: personagem + produto + texto curto do gancho; capa como primeiro frame (0,7s) na montagem.
- Publicar só com **rótulo de IA** e, em tema de saúde, disclaimer — personagem não é médico de verdade, claim de cura derruba conta.
- Selfie no espelho (rosto atrás do celular, legenda de opinião) é formato válido de UGC de produto; lingerie vestida pode ser recusada pelo gerador — rota alternativa: produto dobrado com close, ou modelo segurando a peça.

### Conferência final (impecável antes de entregar)
- [ ] Mesmo rosto/corpo do board em todos os takes.
- [ ] Roupa/fundo rotacionados, crachá/identidade igual e limpo.
- [ ] Uma voz só, casando com a imagem, boca sincronizada, legenda da montagem.
- [ ] Capa pronta, rótulo de IA e disclaimer quando saúde.
- [ ] Produto legível na cor pedida, 9:16, CTA único.
