# Referências que estão escalando (EnrichLabs) + ficha de replicação

Use quando o cliente pedir "referências de preferência", "o que está funcionando", "quero ver anúncios que escalam", ou quando ele não tiver um vídeo de referência para replicar. Tudo é gratuito para navegar e testar; a maioria funciona no site e também conectada direto no Claude.

## 1. Os 7 links e o que cada um faz

| # | Ferramenta | Link completo | O que faz | Quando usar |
|---|---|---|---|---|
| 1 | Winning Meta Ads | https://agent.enrichlabs.ai/ads | Encontra anúncios do Facebook/Instagram que estão performando bem, você escolhe um que combina com sua marca e recria uma versão nova com o seu produto. | Referência de anúncio Meta validado (maioria dos casos de tráfego pago). |
| 2 | Viral Videos | https://agent.enrichlabs.ai/virality/ | Mostra posts e vídeos que explodiram em alcance (TikTok, Instagram, X, YouTube etc.) e explica por que funcionaram, para você recriar o formato. | Formato viral orgânico (gancho, ritmo, tema), não só anúncio. |
| 3 | Winning UGC Ads | https://agent.enrichlabs.ai/ugc | Focado em anúncios estilo UGC (parecer feito por pessoa comum). Pega os que estão escalando e gera uma versão com seu produto + criador de IA. | **Padrão do UGC Creator Affiliate**: referência de anúncio criador. |
| 4 | Viral Launch Videos | https://agent.enrichlabs.ai/launch | Biblioteca de vídeos de lançamento que tiveram milhões de views (muitos de empresas de IA). Gera uma versão animada/motion graphics do seu produto no mesmo estilo. | Lançamento, produto digital, SaaS, app, curso. |
| 5 | Ads made by GPT-6.3 Astra (Oneshot) | https://agent.enrichlabs.ai/oneshot | Você cola o link do seu site e a ferramenta gera 10 anúncios prontos (com imagens, textos etc.). | Cliente só tem o site e quer um pacote inicial de anúncios. |
| 6 | Marketing Skills | https://agent.enrichlabs.ai/skills | Biblioteca de 156 "skills" prontas para instalar no Claude (Meta Ads, UGC, TikTok+Reels, Launch, X, Email): prompts e fluxos prontos. Já puxadas para `skills/enrichlabs/`. | Cliente quer ampliar além do UGC (tráfego, e-mail, lançamento, X). |
| 7 | Competitors' Meta Ads (Adspy) | https://agent.enrichlabs.ai/adspy | Você coloca seu site → a ferramenta descobre seus concorrentes → mostra os anúncios Meta deles que estão rodando há mais tempo → e cria uma versão sua do que você escolher. | Cliente quer ver e superar o que os concorrentes já validaram. |

### Qual link escolher

- Pedido de UGC / anúncio com criador → **Winning UGC Ads** (`/ugc`).
- "Quero ver o que está rodando no Meta" → **Winning Meta Ads** (`/ads`).
- "Quero ver o que viralizou" (orgânico, TikTok, X, YouTube) → **Viral Videos** (`/virality/`).
- "Quero ver meus concorrentes" → **Competitors' Meta Ads** (`/adspy`).
- "Tenho só o link do site" → **Oneshot** (`/oneshot`).
- Lançamento / produto digital / SaaS → **Viral Launch Videos** (`/launch`).
- "Quero mais fluxos e prompts de marketing" → **Marketing Skills** (`/skills`).

## 2. Como puxar os dados

1. **Se tiver navegação/busca web:** abra o link certo, filtre pelo nicho/palavra-chave do cliente, liste 3 a 5 anúncios ou vídeos com maior tempo no ar / maior alcance e preencha a ficha de replicação (seção 4) para cada um. Diga de qual link veio cada referência.
2. **Se não tiver acesso ao site:** entregue ao cliente o link exato e o que trazer de volta: "abra o link, filtre por `<nicho>`, me manda 1 a 3 anúncios/vídeos que estão rodando e me diz qual você quer replicar". Não invente anúncios nem números.
3. **Se o cliente já mandou um vídeo de referência:** não precisa puxar link; vá direto para a ficha de replicação.
4. **Sempre, em qualquer caso**, peça também: **foto da modelo/lead**, **foto do produto** e (se houver) **vídeo de referência** para extrair o workflow. Se o cliente só quer referência, ainda assim peça a foto da modelo e a do produto para já montar o board em seguida.
5. **Regra do playbook:** "Sem referência outlier, sem vídeo." Formato que já venceu tem psicologia comprovada; copie a estrutura (beats e timing), nunca o roteiro palavra por palavra.

## 3. O que extrair de cada referência (resumo)

Para cada referência escolhida, anote:
- as 3 primeiras palavras faladas e o primeiro visual;
- duração total e ritmo (palavras por segundo);
- em que segundo o produto aparece pela primeira vez;
- formato (talking head confissão, green screen reaction, POV problema→solução, unboxing, prova visual, antes/depois…);
- CTA e texto na tela;
- por que funcionou (a explicação do próprio EnrichLabs ou a sua leitura).

Agrupe as referências em 3 formatos para testar e escolha **um** para começar.

## 4. Ficha de replicação (modelo — salve em `referencia.md`)

```
# Ficha de replicação — <produto> / <cliente>
Fonte: <link EnrichLabs ou arquivo do cliente>
Duração: <s> | Plataforma: <Meta/TikTok> | Formato: <talking head | POV | green screen | ...>

## Gancho (0–3 s)
- Fala: "<3 primeiras palavras / frase>"
- Visual: <o que aparece no primeiro frame>
- Texto na tela: "<texto>"

## Estrutura por tempo
| Tempo | Beat | Fala (resumo) | Visual / plano |
|---|---|---|---|
| 0–2 s | Gancho | ... | ... |
| 2–7 s | Dor | ... | ... |
| 7–12 s | Virada | ... | ... |
| 12–22 s | Prova | ... | ... |
| últimos 3 s | CTA | ... | ... |

## Produção
- Cenário e luz: <...>
- Câmera: <frontal selfie | espelho | mão livre | tripé>
- Produto aparece em: <s> e <como>
- Ritmo: <palavras/s>, pausas em <...>
- Som/legenda: <voz, música, estilo de legenda>

## Por que funciona
- <psicologia do formato, gatilho do gancho, prova mostrada>

## O que replicar (beats) e o que trocar (produto, promessa, cenário)
- Manter: <timing, ordem dos beats, tipo de gancho, estilo de câmera>
- Trocar: <roteiro reescrito para o produto do cliente, cenário, produto>
```

Depois da ficha, siga para o roteiro (`references/roteiros-hooks.md`) e para o board (`references/board-consistencia.md`).

## 5. Skills de referência puxadas do site (Marketing Skills)

O site https://agent.enrichlabs.ai/skills oferece 6 pacotes com 156 skills em `SKILL.md` (padrão Claude), baixados em zip por `https://agent.enrichlabs.ai/skills/download?pack=<pacote>`:

| Pacote | Slug (`--pack`) | Conteúdo | Skills |
|---|---|---|---|
| Meta Ads pack | `meta-ads` | anúncios que as marcas escalam no seu nicho, análise de gancho, auditoria de conta | 30 |
| UGC pack | `ugc` | anúncios estilo criador sem criador: roteiros e briefings de UGC que rodam há meses | 24 |
| TikTok + Reels | `short-video` | vídeos outlier de TikTok/Reels, recriar formato, hooks, roteiro, plano semanal | 30 |
| Launch pack | `launch` | lançamentos que viralizaram no X, e-mail de lançamento, waitlist, Product Hunt/HN | 22 |
| X pack | `x` | posts, threads e respostas na sua voz a partir de formatos que espalham | 26 |
| Email pack | `email` | e-mail de lançamento, win-back, assuntos, welcome, carrinho abandonado, pós-compra | 24 |

As skills já estão no projeto em `skills/enrichlabs/<pacote>/<skill>/SKILL.md`, com o índice completo (o que cada uma faz) em `skills/enrichlabs/INDEX.md`. Para puxar de novo ou atualizar:

```bash
python3 scripts/fetch_enrichlabs_skills.py            # todos os pacotes -> skills/enrichlabs
python3 scripts/fetch_enrichlabs_skills.py --pack ugc # só um pacote (ou ugc,meta-ads)
python3 scripts/fetch_enrichlabs_skills.py --list     # lista os pacotes
```

Quando o cliente pedir "puxa as skills do site", "quais skills tem" ou "quero uma skill de e-mail/X/Meta Ads", rode o script (ou leia o `INDEX.md`), escolha as skills do pacote pedido e aplique o `SKILL.md` correspondente como base de referência — sem apagar a UGC Creator Affiliate, que continua sendo o fluxo principal de UGC.
