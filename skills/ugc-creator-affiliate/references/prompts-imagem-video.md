# Prompts de imagem e vídeo (com a identidade travada pelo board)

Regra geral: **imagem primeiro, vídeo depois**. Aprove o frame 9:16 como se fosse foto de celular real antes de animar. Use a linguagem de câmera de celular (`shot on iPhone front camera`, `natural window light`, `slight wide-angle distortion`, `natural skin texture`); evite `cinematic`, `8k`, `masterpiece`, que deixam cara de anúncio. Adicione imperfeições de propósito: fios soltos, fundo levemente bagunçado, luz irregular.

## 1. Prompt reverso da foto do lead

Antes de montar o board, transforme a foto do lead numa descrição em inglês (350–450 palavras) que reproduza a pessoa: mesmo rosto, cabelo, pele, corpo, luz. É tarefa de restauração: precisão vale mais que criatividade.

Passo a passo (não escreva as observações, só use):
1. **Pessoa:** formato do rosto e proporções, olhos e sobrancelhas, nariz, lábios, expressão, sardas, pintas, assimetrias naturais.
2. **Cabelo e maquiagem:** cor e raiz, risca, textura, volume, como cai no rosto e nos ombros; maquiagem e textura da pele.
3. **Corpo e roupa:** tipo físico visível, modelagem, decote, tecido, caimento, acessórios e onde estão.
4. **Pose e ação:** ângulo da cabeça, direção do olhar, mãos, contato com objetos/móveis.
5. **Câmera:** altura e distância, ângulo, parece câmera frontal, selfie no espelho ou mão livre.
6. **Composição e cenário:** recorte, tamanho da pessoa no quadro, fundo, objetos e superfícies.
7. **Luz e cor:** direção da luz, contraste, dureza da sombra, altas luzes, temperatura.
8. **Imperfeições:** fios soltos, leve borrão, dobras de roupa, bagunça, superfícies irregulares — é daqui que vem o real.

Regras: descreva só o que se vê, de forma concreta e positiva; não adivinhe modelo de câmera, idade exata, identidade, etnia, texto ilegível nem o que está fora do quadro; preserve assimetria e proporções, sem embelezar. Escreva em parágrafos, na ordem: pessoa e visual → pose → câmera e composição → cenário → luz → textura. Termine com exclusões para o que a foto erra mais fácil. Entregue só o prompt, em inglês, e a última frase:

```
Final image in vertical 9:16 format.
```

Se a foto do lead for larga, complete teto/chão para 9:16 sem aumentar nem esticar a pessoa, mantendo os objetos importantes do primeiro plano.

### Bloco de identidade (para colar igual em todo prompt)

Máximo 40 palavras, com 2–3 marcas distintas (sardas, pinta, piercing, dente lascado). Cole sempre **exatamente igual**, nunca parafraseie:

```
SAME woman as the reference image: [age], [hair], [skin], [eyes], [2–3 distinct features], [outfit]. Identical face shape, eyebrows, nose, lips and hairline in every shot.
```

## 2. Board de personagem (JSON)

Use o `prompt_compilado` do `character_sheet_ugc_tiktok_shop.json` preenchido via `scripts/board_prompt.py` (veja `references/board-consistencia.md`). Negative prompt do JSON:

```
different faces between panels, identity drift, inconsistent hairstyle, inconsistent outfit, extra people, watermark, logo, brand names, decorative background, colored background, cartoon, anime, illustration, 3D render look, plastic skin, airbrushed skin, beauty filter, distorted hands, extra fingers, duplicated limbs, cropped heads in full-body views, uneven panel sizes, misaligned grid, garbled text, childlike features
```

## 3. Ajustar o frame mestre (a partir do ângulo do board)

Gere o frame 9:16 editando o ângulo do board (referência 1) + foto do produto (referência 2). Troque só o que mudou; não reescreva o prompt inteiro.

**A-roll (pessoa falando) — refs: ângulo do board + foto do produto**

```
Edit the first reference image. Keep the same woman: identical face, eye color, eyebrows, skin texture, hair, and outfit. Change only: [ação e o que ela segura], [plano, ex.: medium close-up from chest up], [detalhes do cenário novo]. She holds the product from the second reference image, exactly the same shape, colors, and un-mirrored packaging text, at a natural real-world size. Candid iPhone front-camera photo, natural light, realistic skin texture, eyes open and looking at the lens, relaxed neutral expression. Only one hand visible; the other arm is out of frame holding the phone. No text, no captions, no watermark. Vertical 9:16.
```

**Ação seguinte (mesma cena) — ref: frame anterior**

```
Edit the first reference image. Keep EVERYTHING identical: the same person, face, outfit, hand position, camera angle, lighting, and the exact same product size and proportions in the same hand. The only change: [estado depois da ação].
```

**B-roll (sem fala) — refs: conforme o caso (ângulo do board / foto do produto / frame da cena)**

```
Candid handheld smartphone photo, real UGC look. [conteúdo e composição]. Same outfit and body as the first reference image; head out of frame. The product from the reference image, exactly the same shape, colors, and un-mirrored text. Same lighting and surfaces as the approved scene. Natural light, slight imperfections. No text, no watermark. Vertical 9:16.
```

## 4. Prompts de vídeo (image-to-video)

**A-roll com áudio (pessoa falando, lip-sync)**

Antes de gerar, confirme a opção de **idioma**: Português do Brasil (`natural, upbeat young Brazilian Portuguese accent`, fala em pt-BR) ou Inglês (`natural, neutral American English accent`, fala em inglês). Templates prontos das 4 combinações (com/sem áudio × pt-BR/en): `references/opcoes-audio-idioma.md`.

```
Vertical 9:16 candid iPhone front-camera selfie video starting exactly from the reference image in the same [cenário]. [Ação: o que ela faz ao dizer tal frase, específico]. PRODUCT LOCK: the [produto: forma, cor, texto da embalagem] keeps the exact same size, colors, and crisp un-mirrored text the whole time, no morphing. She talks fast, energetic rapid-fire delivery, zero pauses between sentences, lively natural expressions and conversational emphasis. She keeps her eyes on the lens, lips perfectly synced. She speaks with a natural [sotaque: upbeat young Brazilian Portuguese | neutral American English] accent. The video is about [N] seconds long. Say only the words in quotes. No music, no captions, no on-screen text, natural room ambience. She says, clearly and completely: "[fala exata no idioma escolhido]"
```

Quer ritmo calmo? Troque a frase de entrega por `calm, warm, natural conversational pace`. Fala longa demais corta a última palavra: mantenha ~3 palavras por segundo.

**A-roll sem áudio (opção "Sem áudio"):** a pessoa reage em silêncio, boca fechada, sem falar; a mensagem vai no texto na tela (editado depois). O `gen_video.py --no-audio` acrescenta a trava `NO SPEECH` no prompt.

```
Vertical 9:16 candid iPhone front-camera selfie video starting exactly from the reference image in the same [cenário]. The woman reacts silently: [gesto], lips closed, no talking. PRODUCT LOCK: the [produto] keeps the exact same size, colors, and crisp un-mirrored text the whole time, no morphing. The video is about [N] seconds long. No speech, no lip movement, no voice-over, no dialogue, no music, no captions, no on-screen text, subtle natural room ambience.
```

**B-roll (sem fala)**

```
Vertical 9:16 candid handheld smartphone B-roll footage starting exactly from the reference image. Locked-off phone camera with very slight natural sway, no zoom. [Ação, a mais simples possível, uma vez só]. PRODUCT LOCK: [produto]. Natural human anatomy, no morphing. The video is about [N] seconds long. No speech, no music, no captions, no on-screen text, [som ambiente, ex.: subtle ice clink].
```

Regras: 3–5 s por trecho (até ~10 s), movimento pequeno (falar, inclinar cabeça, segurar o produto), evitar andar/girar/levantar, e descrever exatamente como a mão segura o produto.

## 5. Rota Muse (grátis): trocar a pessoa da base pela foto do board

O cliente grava a base falando o roteiro (celular em pé, luz de janela de frente, uma vez só, roupa lisa, 0,5 s parado no início e no fim). No Muse, mande na mesma mensagem: o vídeo + a foto (ângulo do board) + o prompt.

**Mantendo a fala original**

```
Edite o vídeo: troque a pessoa do vídeo pela pessoa da imagem (o rosto, o cabelo, o tom de pele, a roupa) e mantenha todo o resto igual: o cenário, os móveis, a luz, o enquadramento, os gestos das mãos, os objetos na mão, o movimento da câmera e o tempo.
Ela fala exatamente as mesmas palavras do vídeo original, com voz feminina natural, sotaque brasileiro, como se estivesse gravando no celular.
Mantenha exatamente o formato 9:16 e a mesma duração.
```

**Com fala nova (o que está entre aspas é o que ela fala)**

```
Edite o vídeo: troque a pessoa do vídeo pela pessoa da imagem e mantenha todo o resto igual: o cenário, a luz, o enquadramento, os gestos e o tempo.
Em vez da fala original, ela diz exatamente isto, nada a mais: "{fala que caiba no tempo, ~3 palavras por segundo}"
Voz feminina natural, [sotaque brasileiro, tom de áudio de WhatsApp | inglês americano neutro].
Mantenha exatamente o formato 9:16 e a mesma duração.
```

No idioma **Inglês**, mantenha a voz `em inglês americano neutro` (prompts completos por idioma em `references/opcoes-audio-idioma.md`). No modo **Sem áudio**, troque por: "Mantenha a pessoa em silêncio: sem fala, sem voz, sem mexer a boca e sem nenhum áudio além do som ambiente."

**Vários personagens no mesmo vídeo ("eu, depois ela")**

```
Edite o vídeo usando as imagens: imagem 1 = personagem 1, imagem 2 = personagem 2.
Linha do tempo:
- de 0:00 até o estalo de dedo ({0:09}): mantenha a pessoa original, sem nenhuma mudança;
- no estalo de dedo ({0:09}): corte seco para a personagem 1, que continua até {0:18};
- em {0:18}: corte seco para a personagem 2, que continua até {0:28};
- em {0:28}: volte para a pessoa original até o fim.
Copie cada personagem da imagem com fidelidade e mantenha igual do começo ao fim do trecho: rosto, olhos, cabelo (cor, comprimento, penteado), tom de pele, idade, corpo, roupa e acessórios.
Mantenha todo o resto igual ao original: cenário, móveis, luz, enquadramento, câmera, gestos, objetos na mão e o tempo.
Cada pessoa fala exatamente as mesmas palavras do vídeo original no trecho dela, com voz natural, sotaque brasileiro e boca sincronizada.
Sem transição, sem efeito, só corte seco nos tempos marcados. Mantenha exatamente 9:16 e a mesma duração.
```

Regras: diga o que tem que ficar igual; escreva "exatamente 9:16"; se o Muse recusar, reescreva sem exageros e sem nome de pessoa real; se não respeitar os tempos, gere o vídeo inteiro uma vez por personagem e junte na edição.

## 6. Conferência do resultado (prompt de QA)

```
Assista este anúncio como um espectador desconfiado.
Roteiro que ele deveria falar: {cole o roteiro}
Me diga, com o tempo de cada coisa:
1) palavra que foi trocada, cortada ou acrescentada;
2) o que denuncia IA: mãos, dentes, olhos, pele, objeto mudando, cenário mudando;
3) o que parece anúncio em vez de pessoa falando.
Depois me dê UMA mudança no prompt, a menor que conserta o pior problema.
```

| Problema | O que mudar |
|---|---|
| Fala diferente do roteiro | encurte o roteiro; use "exatamente isto, nada a mais" |
| Última palavra cortada | fala nova longa demais pro tempo; corte palavras |
| Rosto muda no meio | mesma foto de referência frontal e bem iluminada; peça "mesmo rosto o vídeo todo" |
| Cenário mudou | liste no prompt o que tem que ficar igual |
| Saiu deitado | escreva "exatamente 9:16" |
| Muse recusou | reescreva sem exageros e sem nomes de pessoas reais |
| Produto derrete / texto espelhado | repita o PRODUCT LOCK; prefira plano com o produto parado e a embalagem legível |

## 7. Ferramentas e chaves (só ambiente)

- **Imagem:** Gemini API `gemini-3-pro-image-preview` (Nano Banana Pro) — `scripts/gen_image.py`, chave `GEMINI_API_KEY`; opcionais `GEMINI_BASE_URL`, `GEMINI_IMAGE_MODEL`. Fallback manual: GPT-Image, Flux, Seedream, Midjourney (mesmos prompts, anexando a foto do lead/produto).
- **Vídeo:** Muse via muse2api (`MUSE2API_BASE`, padrão `http://127.0.0.1:18610`, e `MUSE2API_KEY`) — `scripts/gen_video.py`. Rota paga alternativa: Seedance 2.5 (ElevenLabs) ou Kling/Veo; rascunho em baixa resolução, só o vencedor em alta.
- **Chaves:** `~/.ugc-creator-affiliate/.env` ou variáveis de ambiente. Nunca no chat, nunca em arquivo do projeto, nunca impressas.

```bash
python3 scripts/gen_image.py --prompt-file prompts/frame_A01.txt --ref board/selfie-falando.png --ref produto.jpg --aspect 9:16 --out frames/A01.png
python3 scripts/gen_video.py jobs/lote1.json clips/ --lang pt-BR --audio
python3 scripts/gen_video.py jobs/lote1.json clips/ --lang en --no-audio --dry-run
```
