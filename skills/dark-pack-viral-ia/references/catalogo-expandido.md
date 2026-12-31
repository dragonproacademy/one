# Catálogo expandido Dark Pack — inventário completo do radar AI Century

> **O que é isto:** mapa completo do que foi escaneado no AI Century (aicenturies.com) em 2026-12-29, pra escolher formato, pauta e ferramenta sem ficar preso nos 70 formatos dos prompts completos. **Nome de formato é ideia; prompt, roteiro, personagem e texto aqui são originais nossos, em português.** Os termos do site proíbem revender/compartilhar/redistribuir arquivos e prompts deles como coleção — por isso aqui não tem prompt copiado, só inventário de nomes/categorias + template nosso por categoria. Contagens são do escaneamento de 2026-12-29 e podem mudar; views alegadas pelo site não têm fonte auditável, tratar como vitrine, não como dado.

## Placar do inventário (2026-12-29)

| Seção do site | Contagem | Pra que serve no nosso sistema |
|---|---:|---|
| Tutoriais (home) | **110 posts** | Radar de formato viral já testado por alguém |
| Agent Skills Library | **~53 skills únicas, 10 categorias** | Ideia de formato + fluxo entrada→saída |
| Loja (downloads ZIP) | **79 produtos**, quase todos US$ 0 | Skills avulsas + packs de referência |
| Prompt Library | **86 prompts** (imagem/retrato) | Referência visual; cuidado com IP alheio |
| Best Niches | **136 nichos, 12 categorias** | Pauta: onde tem audiência sem aparecer |
| AI Tools Directory | **157 ferramentas** de terceiros | Escolher gerador/voz/edição por custo |
| Dark Pack (nosso) | **70 formatos** com prompt original completo | O que já dá pra gerar hoje: `prompts-completos.md` |

**Como vira dinheiro, em 1 frase:** inventário não vende; vende **1 formato escolhido + 30 vídeos + número lido**. O catálogo serve pra escolher certo uma vez, não pra trocar toda semana.

---

## 1) Tutoriais — 110 posts

- **Onde:** https://aicenturies.com/ · filtros: Recommended, AI Shorts, YouTube Automation, Claude Skills, All Posts · busca + ordenação Latest/Oldest/Most Watched.
- **Exemplos recentes escaneados:** Pixel Art Injury, Wojak, Swap Anyone Into Any Video, **Viral AI Micro Dramas**, Recreate Any Viral 3D Animation Style, 3D Stickman Shorts, Retro PS2 City.
- **Entrada → saída:** tema/formato → tutorial passo a passo (geralmente vídeo + skill ligada).
- **Uso nosso:** pauta e prova de formato. Tutorial mostra que o formato existe e roda; roteiro, personagem e prompt a gente escreve do zero em português.

**Template nosso — transformar tutorial em vídeo próprio:**
```text
Formato (ideia, 3 palavras): [ex.: micro-drama de traição]
Meu personagem próprio: [nome, roupa fixa, traço fixo]
Gancho 0–3s (frase que amigo repete): "[...]"
Cenas (1 ação por cena, 5–8s cada): 1) [...] 2) [...] 3) [...] 4) virada [...]
Fala/legenda PT-BR, 2–4 palavras por vez. Capa: 3 palavras grandes.
CTA conforme o dinheiro: seguir a série / link do produto / comentar a palavra.
Evitar: copiar roteiro, rosto, marca, áudio ou cena idêntica da referência.
```

## 2) Agent Skills Library — ~53 skills, 10 categorias

- **Onde:** https://aicenturies.com/agent-skills-library/ · todas marcadas "Needs the MCP" no escaneamento. MCP: https://aicenturies.com/mcp (sem autenticação na data; MCP de terceiro recebe os argumentos da conversa e registra logs — só conectar com aprovação do dono da conta, nunca mandar chave/dado sensível).
- IDs citados no site: AC94 Niche Cloner, AC45 Low Poly, AC17 Comic Studio, AC7 Anime Studio, AC10 Break The Screen, AC65 Retro Toons, AC15 Character Sheet Master, AC2 2D Cartoon, AC59 Painterly 3D, AC54 Environment Maker, AC71 Seedance Studio.
- Abaixo: **todos os nomes escaneados**, com entrada→saída resumida nas nossas palavras. Repetições entre categorias existem no próprio site (ex.: Pet Comedy, Handcraft Designs, Macro ASMR, Hydraulic Press, Mechanical Toy aparecem 2×); por isso a soma das categorias passa de 53 e o número honesto é "~53 únicas".

### 2.1 AI Shorts (8)
Pixel Science · Zelva Studio · Mini Kittens · Vertical Sprint · Lava Drop · Funny Animal Stunts · POV Water Slide · Pet Comedy.
- Ideia: acidente/fato pequeno em pixel art; história real narrada 60–105s com personagem travado; gatinhos mini em cena impossível; personagem atravessando estrutura; objeto caindo em lava; animal acrobata; tobogã em POV; pet virando história.

**Template nosso — AI Shorts:**
```text
Personagem fixo: [descrição curta repetida palavra por palavra em toda cena]
Situação impossível/simples: [1 ideia]
Cena 1 (gancho visual 0–3s): [ação] · Cena 2: [complicação] · Cena 3: [virada engraçada/emocionante]
Câmera: [fixa/zoom lento/POV] · Luz: [única, definida] · Cenário único: [...]
Som: [efeito/voz curta PT-BR] · Legenda na edição, nunca queimada. Capa 3 palavras.
```

### 2.2 Claude Code (1)
Niche Cloner (AC94) — pasta de vídeos de referência → mede estilo, monta estúdio em código (Remotion+Three.js), recria 1 vídeo com material próprio, narra e julga até igualar o **estilo**.
- Uso nosso: só modelar estrutura/ritmo com personagem e roteiro próprios. Nunca clonar rosto, marca, roteiro ou áudio de terceiro. Exige computador e setup técnico; custo de setup alto, custo por vídeo baixo.

**Template nosso — clonar formato (não conteúdo):**
```text
Referência: [link] · O que vou modelar: [duração, nº de cenas, ritmo, onde entra a virada]
O que é MEU e diferente: [personagem, tema, falas, cenário, produto]
Roteiro próprio cena a cena: [...] · Prova: postar e ler retenção 48h contra a minha média.
```

### 2.3 Cinematic Filmmaking (8)
Cast Swap · Magi Studio · Wan Studio · Seedance Studio · Kling AI Studio · Frame Match Character · MAGI-2 Anime · Image Recreation PRO.
- Ideia: folha de personagem + storyboard + prompt temporizado por cena no modelo de vídeo escolhido; recriar frame/imagem com personagem próprio.
- ⚠️ Cast Swap = trocar elenco de clipe alheio: risco alto de imagem de terceiro. **Evitar em uso comercial**; preferir personagem próprio do zero.

**Template nosso — cena cinematográfica consistente:**
```text
Folha do personagem (fixa): [rosto, cabelo, roupa, traço, expressões]
Ambiente fixo: [lugar, luz, paleta]
Cena [n] ([x–y]s): personagem + 1 ação só + câmera [movimento] + fala curta "[...]"
Repetir o bloco fixo palavra por palavra em toda cena. Mudou o rosto = regenera.
```

### 2.4 ASMR (7)
Handcraft Designs · Macro ASMR · Slime Face · Make ASMR Images And Prompts · ASMR Mouth Eating · Hydraulic Press · Doodle ASMR.
- Ideia: textura, macro fundo preto, prensa esmagando, desenho em mundo real molhado. Sem idioma, loop natural.
- ⚠️ Comer em macro e prensa: conferir política da plataforma; variar objeto/ângulo pra não cair em conteúdo repetitivo.

**Template nosso — ASMR/satisfying:**
```text
Objeto: [um só] · Fundo: [preto/limpo] · Câmera macro fixa, luz lateral definida.
Ação única e lenta: [apertar/cortar/deslizar] do começo ao fim, sem corte no meio.
Som real do material em destaque, sem fala. Loop: último frame combina com o primeiro.
Capa: objeto + 2 palavras. Variar objeto a cada vídeo, manter o ritual.
```

### 2.5 YouTube Automation (7)
Low Poly (PS1/PSX) · Comic Studio · Anime Studio · Retro Toons (anos 1930) · 2D Cartoon Animations · Painterly 3D · Break The Screen.
- Ideia: mesmo roteiro, **estilo visual travado vira a marca do canal**; efeito saindo da tela.

**Template nosso — estilo travado:**
```text
Estilo do canal (1 só, pra sempre): [ex.: desenho 2D simples, contorno grosso, 3 cores]
Personagens fixos: [2 no máximo, folha de referência]
Roteiro 30–60s: gancho 3s → problema → virada → frase final repetível.
Prompt por cena = bloco de estilo fixo + ação da cena. Nunca misturar estilo no mesmo canal.
```

### 2.6 Styles (5)
PS2 Style + repetições de Low Poly, Comic, Anime, Painterly.
- Ideia: vídeo curto em estética de jogo antigo; promo de marca nesse estilo; folha de personagem a partir de foto própria.
- ⚠️ Estética de jogo é ideia; personagem/marca de jogo famoso é IP alheio — não usar comercialmente.

**Template nosso — promo em estilo retrô:**
```text
Produto/marca própria: [...] · Cenário retrô genérico (sem marca de jogo): [...]
Cena 1: personagem próprio entra · Cena 2: usa o produto · Cena 3: resultado + CTA falado.
Texto na tela só na edição. Preço/CTA só se for verdade e estiver na página de venda.
```

### 2.7 Advertisement / venda (3)
Brand Cartoon · Skeleton Shorts · Object Talk.
- Ideia: logo vira mascote falante (~30s, **sem CTA no formato original — a gente acrescenta oferta, prova e CTA**); esqueleto 3D falante; objeto/produto falante em 10s (1 objeto = 5 vídeos, 5 humores).

**Template nosso — objeto/produto falante que vende:**
```text
Personagem: [objeto da casa brasileira/produto] 3D simpático, cenário único, câmera fixa.
Fala 10s ≈ 25 palavras: dor engraçada → virada → "tá no carrinho/link" (só se estiver mesmo).
5 variações: reclama, ensina, compara, confessa, desafia. Capa: objeto + dor em 3 palavras.
Sem promessa de cura/resultado; produto fiel ao real (cor, tamanho, função).
```

### 2.8 Animals & Pets (8)
Pet Comedy · Dragon Ride POV · Dancing Pet · Animal Diving · Podcast Animal · X-Ray Animal Reference · Animal X-Ray Shorts · Micro Camera Animal.
- Ideia: animal em situação impossível engraçada; pet dançando/podcast; documentário macro de animal.
- ⚠️ Animal real: nada de cena que machuque/estresse; IA marcada na postagem.

**Template nosso — animal impossível:**
```text
Animal/personagem fixo: [...] · Situação impossível inofensiva: [...]
3 cenas curtas, 1 ação cada, reação final engraçada. Som ambiente + 1 efeito.
Legenda curta PT-BR. Série: mesmo animal, situação nova todo dia.
```

### 2.9 DIY & Crafts (7)
Cardboard Crafts · Fruitcraft · Woodcraft · Handcraft Designs · Mechanical Toy Creator · Fruit Mold · Topiary Shorts.
- Ideia: construir/esculpir em timelapse satisfatório: papelão, fruta, madeira, brinquedo mecânico, topiaria.

**Template nosso — construção satisfatória:**
```text
Material único: [papelão/madeira/fruta] · Objeto final: [...]
Timelapse câmera fixa: material bruto → cortes → montagem → objeto pronto em uso.
Mãos genéricas, sem rosto/marca. Som do material. Capa: antes/depois em 1 imagem.
```

### 2.10 Oddly Satisfying (8)
Room Glow Up · Mechanical Toy Creator · Macro ASMR · Slime Face · Floor Transformation · Restoration Timelapse · Hydraulic Press · Rust Removal.
- Ideia: antes/depois e limpeza em loop: cômodo, piso, restauração, ferrugem saindo.

**Template nosso — antes/depois:**
```text
Mesmo ângulo travado do início ao fim. Estado inicial feio/sujo bem visível (0–3s).
Transformação em 3–4 estágios claros. Estado final limpo/novo segurando 2s (loop).
Sem fala; som ambiente. Variar cômodo/objeto; manter ângulo e ritual.
```

## 3) Loja — 79 produtos

- **Onde:** https://aicenturies.com/shop/ · "1 free product every day" no escaneamento; quase tudo US$ 0.
- **Pagos a US$ 4,99 (3):** Blender To Seedance Skill · Skeleton Reference Mega Pack (100+) · Wojak Character Mega Pack (50+).
- **Members only US$ 0 (1):** Football Kit Reference pack.
- **Nomes extras escaneados além das skills da biblioteca:** Fruit Slicer, Relight, Blocky World, Paper Explainer, Poly Skit, Environment Maker, Jean Phil Reference Images, Zelva Studio Character Sheets, Wojak Studio, Wojak Scene Generator, Viral Stage, Stickman Visuals, 3D Stickman, Roblox Shorts, Mini Rescue, Matchstick Shorts, Guru Short Maker, Fruit Movie Maker, Fruit Avatar, Food Eating Itself, Every Explained, Dream Core Studio Pro, DIY Cement Planter, Claymation Shorts, Character Sheet Master, Celebrity Walk Out, Car Evolution, Abandoned Movie Scenes, Giant Cam, Dream Drive, Magic Tricks, Fruit Carving, Cardboard Build, Woodcraft Carving.
- **Produtos-chave com URL verificada no escaneamento:** Object Talk, Brand Cartoon, Blender To Seedance, Zelva Studio, Magi Studio, Pet Comedy, 3D Stickman, Roblox Shorts (block-story), Pixel Science, Wojak Studio, Magic Tricks, Cardboard Build — padrão https://aicenturies.com/product/<nome>/ (conferir na loja antes de citar link pra alguém; slug individual dos 79 **não** foi todo verificado).
- **Limite honesto:** os 79 se sobrepõem às ~53 skills (mesmo formato aparece na biblioteca e na loja). Não somar 53+79 como se fossem 132 formatos diferentes.
- ⚠️ Celebrity Walk Out / Jean Phil Reference / packs de referência: imagem de pessoa real — risco jurídico, evitar comercial. Packs pagos de referência (Skeleton/Wojak): dá pra gerar folha própria grátis com personagem nosso; só pagar se tempo valer mais que US$ 5.
- Termos: uso comercial do prompt **comprado** permitido; redistribuir arquivo/prompt como coleção, proibido. Checkout/cartão/Pix pra item grátis: **não confirmado** no escaneamento.

**Template nosso — usar item da loja sem depender dele:**
```text
Formato escolhido (nome): [...] · O que ele faz em 1 frase: [...]
Minha versão: personagem próprio + roteiro PT-BR + prompt escrito por mim (templates deste catálogo).
Custo real: [crédito de vídeo/voz ou render local] dito antes de gerar lote.
```

## 4) Prompt Library — 86 prompts

- **Onde:** https://aicenturies.com/prompt-library/ · filtros All/Image/Video, ordenação Featured/Most Viewed/Most Liked/Viral Only.
- **Categorias e contagens:** Cinematic **42** · Football **18** · Portrait **15** · Art & Design **6** · Styles **3** · Product **2** · Branding **0** · Video **0** · Camera Movement **0**. Total **86**.
- **Leitura simples:** é biblioteca de **imagem/retrato**, não de vídeo nem de produto. Serve pra capa, personagem e referência visual.
- ⚠️ Muitos prompts citam IP alheio (filme/jogo/marca). Em vídeo comercial: trocar por personagem/marca próprios. Não copiar o prompt; modelar a ideia de composição.

**Template nosso — imagem/capa a partir de ideia de prompt:**
```text
Sujeito próprio: [personagem/produto] · Composição: [close/plano médio, onde olha]
Luz e cor: [definidas] · Fundo: [simples, contraste alto pra capa]
Texto da capa: 3 palavras grandes, adicionado na edição (nunca pedir texto pra IA gerar).
```

## 5) Best Niches — 136 nichos, 12 categorias

- **Onde:** https://aicenturies.com/best-faceless-niches/
- **Categorias e contagens:** Storytelling **18** · Tech & Science **19** · Comedy & Skits **16** · Horror & Survival **16** · History & Facts **13** · Satisfying & ASMR **13** · Education **11** · Gaming **8** · Nostalgia & Aesthetics **8** · Psychology **6** · Animals & Pets **5** · Fitness & Sports **3**. Total **136**.
- Cada nicho mostra "best video X views" (até 407M em Nostalgia) **sem fonte/data** — vitrine, não dado. Usar como pauta, validar com o próprio número.
- ⚠️ Horror/saúde/fitness: sem promessa de cura, sem susto com pessoa real, conferir política da plataforma. Gaming/nostalgia: IP alheio é o risco nº 1.

**Template nosso — nicho virar pauta de 30 dias:**
```text
Nicho: [...] · Público em 1 frase: [...] · Como vira dinheiro: [views/afiliado/produto/serviço]
30 ganchos escritos antes de gerar (1 linha cada). Formato visual único do canal: [...]
Postar 1/dia, ler 48h: retenção, compartilhamento, clique. Top 3 ganchos viram série.
```

## 6) AI Tools Directory — 157 ferramentas

- **Onde:** https://aicenturies.com/ai-tools-directory/ · diretório de terceiros com afiliados, não ferramenta própria; tem classificação errada ocasional — conferir na fonte antes de assinar.
- **Por preço:** Free **36** · Freemium **92** · Free Trial **9** · Paid **20**. Total **157**.
- **Por categoria:** Avatars **13** · Video **26** · Image **21** · Voice **18** · Website **16** · 3D **19** · All-in-one **19** · Chatbots **6** · Agent Workflows **20** · MCP **5**. (Categorias se sobrepõem; soma passa de 157.)
- **Recomendadas no topo no escaneamento:** OpenArt, Higgsfield, ElevenLabs, HeyGen, Opus Clip, Kling AI, CapCut.
- **Regra nossa de custo:** 1 ferramenta de vídeo + 1 de voz com licença comercial + editor grátis (CapCut/DaVinci) já roda o canal. Plano grátis de voz/vídeo muitas vezes proíbe uso comercial e põe marca d'água — conferir antes de postar pra vender. Render local em código (Remotion/ComfyUI/Blender/Piper/Whisper) zera crédito, cobra setup.

**Template nosso — escolher ferramenta sem queimar dinheiro:**
```text
Trabalho: [gerar vídeo/voz/imagem/editar] · Volume: [vídeos/dia]
Opção grátis/local: [...] limite: [...] · Opção paga: [...] custo por vídeo: [...]
Licença comercial confirmada? [sim/não, onde li] · Decisão: começar pela mais barata que libera vender.
```

## 7) Skeleton, novelinha, doraminha e micro-drama — onde mora cada um

Quem procura "skill de novelinha" não acha com esse nome porque **não existe skill separada com esse nome** no inventário escaneado. O que existe, e como a gente monta:

| Procura | O que existe no radar | Como montamos (original nosso) |
|---|---|---|
| **Skeleton / esqueleto falante** | Skeleton Shorts (Advertisement) + Skeleton Reference Mega Pack pago na loja | Esqueleto 3D simpático **próprio**, série de corpo/hábito/postura, apontando pro osso da dica. Saúde só hábito/curiosidade, sem cura. Folha de referência nossa, sem comprar pack. |
| **Novelinha / doraminha** | Tutorial "Viral AI Micro Dramas" + Zelva Studio (história narrada) + Storytelling (18 nichos) | Micro-drama nosso: 2 personagens fixos, conflito em 3 cenas, virada no fim, gancho pro próximo episódio. Roteiro PT-BR original, nunca copiar drama alheio. |
| **História narrada** | Zelva Studio 60–105s | Fato real curioso com checagem, personagem/cenário travados, 1 prompt por cena. |
| **"168 modelos"** | Nenhuma contagem escaneada fecha 168 sozinha: 110 tutoriais, ~53 skills, 79 loja, 86 prompts, 136 nichos, 157 ferramentas, 70 formatos nossos | Não prometer 168. Número honesto pra falar: inventário acima + 70 formatos com prompt completo nosso. Se alguém viu 168 em anúncio, pedir onde viu e corrigir o anúncio. |

**Template nosso — novelinha/micro-drama (episódio de 30–60s):**
```text
Personagens fixos (2): [nome, roupa, traço — folha de referência reusada]
Conflito do episódio em 1 frase: [quem quer o quê, quem atrapalha]
Cena 1 (0–3s gancho): frase de impacto "[...]"
Cena 2: complicação · Cena 3: virada · Cena 4: gancho do próximo episódio "[...]"
Falas curtas PT-BR, legenda 2–4 palavras. Capa: rosto + 3 palavras do conflito.
Série: mesmo elenco, conflito novo; episódio que segura vira arco de 5.
```

**Template nosso — skeleton falante:**
```text
Esqueleto 3D próprio, fundo limpo, câmera fixa na cintura pra cima.
Dica de hábito em 10–20s: "[hábito simples]" apontando pro osso/músculo da dica.
Sem diagnóstico, sem cura, sem antes/depois de corpo. Fecho repetível da série: "[...]"
```

## 8) Como escolher, testar e medir dinheiro

1. **Escolher 1 formato** que combina com o que a pessoa já sabe/vende. Critério simples: consigo fazer 30 vídeos disso sem enjoar e sem gastar muito? Tem caminho claro pra dinheiro (views, afiliado, produto, serviço)?
2. **Escrever 10 ganchos** em português antes de gerar qualquer vídeo. Gancho fraco = formato morto, mesmo com imagem bonita.
3. **Lote pequeno, todo dia:** gerar, postar 1–3/dia no mesmo formato, capa em todos, rótulo de IA na postagem.
4. **Ler número em 48h:** views, retenção (quanto assiste), compartilhamentos, cliques, vendas. Comparar com a **própria média**, não com view alegada de site.
5. **30 vídeos sem retenção = troca o formato.** Retenção boa = vira série e dobra a aposta no gancho que segurou.
6. **Dinheiro na conta:** custo por vídeo (crédito+voz+tempo) × vídeos no mês, contra o que entrou (monetização/afiliado/venda). Formato que só dá view e nunca clique serve pra audiência, não pra caixa — decidir sabendo disso.
7. **UGC de produto:** o radar é fraco aqui (2 prompts de produto, Brand Cartoon sem CTA). Pra vender: Object Talk adaptado como gancho + oferta/prova/CTA nossos, ou UGC Creator Affiliate. Não prometer que catálogo dark sozinho vende produto.

## 9) Travas (valem pra todo o catálogo)

- Sem IP alheio em uso comercial: personagem de filme/jogo/anime, marca famosa, rosto de famoso/pessoa real.
- Sem copiar prompt, arquivo, roteiro ou cena de terceiro como coleção; ideia e formato se modelam, texto é nosso.
- Sem promessa de ganho, views, monetização ou cura. Promessa é sistema + constância + número.
- Rótulo de IA na postagem; voz/vídeo com licença comercial conferida antes de vender.
- Conteúdo repetitivo idêntico derruba canal: variar tema/objeto/gancho, manter formato e personagem.
- MCP/site de terceiro só com aprovação do dono da conta; nunca chave ou dado sensível no chat nem em argumento de ferramenta externa.

## Fontes do escaneamento (2026-12-29)

- https://aicenturies.com/ · https://aicenturies.com/agent-skills-library/ · https://aicenturies.com/shop/
- https://aicenturies.com/prompt-library/ · https://aicenturies.com/best-faceless-niches/ · https://aicenturies.com/ai-tools-directory/
- https://aicenturies.com/mcp · https://aicenturies.com/install-agent-skills/
- https://aicenturies.com/terms-conditions/ · https://aicenturies.com/privacy-policy/
