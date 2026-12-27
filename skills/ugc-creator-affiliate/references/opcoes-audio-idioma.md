# Opções do usuário: áudio e idioma

Pergunte sempre na mesma mensagem dos 3 arquivos (foto da modelo, foto do produto, vídeo de referência). O usuário escolhe as duas opções; se não responder, siga o padrão e diga o que assumiu.

Frase pronta: "Só me confirma mais duas coisas: **Com áudio** (fala + lip-sync) ou **Sem áudio** (vídeo mudo, texto na tela)? E o criativo em **Português do Brasil** ou **Inglês**?"

| Opção | Escolhas | Padrão |
|---|---|---|
| Áudio | **Com áudio** (fala + lip-sync) · **Sem áudio** (vídeo mudo, texto na tela) | Com áudio |
| Idioma | **Português do Brasil** (pt-BR) · **Inglês** (en) | Português do Brasil |

## O que muda em cada opção

### Idioma (Português do Brasil / Inglês)
- Roteiro, 3 ganchos, fala entre aspas, texto na tela, legenda, CTA, texto de publicação e UTM saem no idioma escolhido, com escrita e gírias locais.
- **Português do Brasil:** sotaque brasileiro natural; CTA "link na bio".
- **Inglês:** inglês americano neutro, frases curtas; CTA "link in bio".
- Prompts técnicos de imagem e vídeo continuam em inglês (os modelos obedecem melhor); só a fala e o texto na tela mudam.
- Não traduza ao pé da letra: reescreva o gancho no ritmo do idioma (~3 palavras/s nos dois; 30 s ≈ 90 palavras, 20 s ≈ 60).
- Em inglês, os exemplos de `references/roteiros-hooks.md` servem de estrutura, não de texto para copiar.

### Com áudio (padrão)
- A-roll com fala e lip-sync; B-roll sem fala; som ambiente; legenda de 2–4 palavras.
- Prompt de vídeo leva a trava `AUDIO/DIALOGUE LOCK: Brazilian Portuguese (pt-BR)` ou `English (en)` com a fala exata entre aspas.

### Sem áudio
- O roteiro vira **roteiro de texto na tela**: 4–6 cartelas de até 5–6 palavras cada (gancho → dor → virada → prova → CTA), nos mesmos tempos do roteiro falado.
- Os 3 ganchos são escritos para funcionar **sem som**: frase curta, impacto visual nos 3 primeiros segundos.
- Plano visual: A-roll vira reação/gesto olhando para a câmera sem falar; B-roll mostra o produto; o texto entra na edição, nunca gerado pela IA.
- O prompt de vídeo leva a trava `NO SPEECH` (o `gen_video.py --no-audio` já acrescenta): sem fala, sem voz, sem mexer a boca, sem música, sem legenda e sem texto na tela.
- Rota Muse: grave a base em silêncio (só gestos e expressões) e use o prompt sem fala abaixo.
- Entrega: roteiro de texto na tela, texto de publicação, edição com texto grande dentro da zona segura; música não é obrigatória.

## Comandos do gen_video.py por combinação

| Combinação | Comando |
|---|---|
| Com áudio + Português do Brasil (padrão) | `python3 scripts/gen_video.py jobs/lote1.json clips/ --lang pt-BR --audio` |
| Com áudio + Inglês | `python3 scripts/gen_video.py jobs/lote1.json clips/ --lang en --audio` |
| Sem áudio + Português do Brasil | `python3 scripts/gen_video.py jobs/lote1.json clips/ --lang pt-BR --no-audio` |
| Sem áudio + Inglês | `python3 scripts/gen_video.py jobs/lote1.json clips/ --lang en --no-audio` |
| Conferir os prompts finais sem gerar | acrescente `--dry-run` |

As mesmas opções podem ir no JSON de cada job: `"language": "en"` e `"audio": false`. A opção passada na linha de comando vale para o lote todo e sobrescreve a do job. Idioma inválido falha com `Idioma inválido` e não envia nada.

## Prompts de vídeo por combinação

### A-roll com áudio em Português do Brasil
```
Vertical 9:16 candid iPhone front-camera selfie video starting exactly from the reference image in the same [cenário]. [Ação específica]. PRODUCT LOCK: the [produto] keeps the exact same size, colors, and crisp un-mirrored text the whole time, no morphing. She talks fast, energetic rapid-fire delivery, lively natural expressions. She keeps her eyes on the lens, lips perfectly synced. She speaks with a natural, upbeat young Brazilian Portuguese accent. The video is about [N] seconds long. Say only the words in quotes. No music, no captions, no on-screen text, natural room ambience. She says, clearly and completely: "[fala exata em português do Brasil]"
```

### A-roll com áudio em Inglês
```
Vertical 9:16 candid iPhone front-camera selfie video starting exactly from the reference image in the same [setting]. [Specific action]. PRODUCT LOCK: the [product] keeps the exact same size, colors, and crisp un-mirrored text the whole time, no morphing. She talks fast, energetic rapid-fire delivery, lively natural expressions. She keeps her eyes on the lens, lips perfectly synced. She speaks with a natural, neutral American English accent. The video is about [N] seconds long. Say only the words in quotes. No music, no captions, no on-screen text, natural room ambience. She says, clearly and completely: "[exact line in English]"
```

### A-roll sem áudio (qualquer idioma)
```
Vertical 9:16 candid iPhone front-camera selfie video starting exactly from the reference image in the same [cenário]. The woman reacts silently: [gesto, ex.: looks at the camera, surprised expression, points at the product], lips closed, no talking. PRODUCT LOCK: the [produto] keeps the exact same size, colors, and crisp un-mirrored text the whole time, no morphing. The video is about [N] seconds long. No speech, no lip movement, no voice-over, no dialogue, no music, no captions, no on-screen text, subtle natural room ambience.
```

### B-roll (sempre sem fala)
```
Vertical 9:16 candid handheld smartphone B-roll footage starting exactly from the reference image. Locked-off phone camera with very slight natural sway, no zoom. [Ação, a mais simples possível, uma vez só]. PRODUCT LOCK: [produto]. Natural human anatomy, no morphing. The video is about [N] seconds long. No speech, no music, no captions, no on-screen text, [som ambiente].
```

## Rota Muse por combinação

**Com áudio em Português do Brasil**
```
Edite o vídeo: troque a pessoa do vídeo pela pessoa da imagem e mantenha todo o resto igual: cenário, luz, enquadramento, gestos, objetos na mão, câmera e tempo.
Ela fala exatamente as mesmas palavras do vídeo original, com voz feminina natural, sotaque brasileiro, como se estivesse gravando no celular.
Mantenha exatamente o formato 9:16 e a mesma duração.
```

**Com áudio em Inglês**
```
Edite o vídeo: troque a pessoa do vídeo pela pessoa da imagem e mantenha todo o resto igual: cenário, luz, enquadramento, gestos, objetos na mão, câmera e tempo.
Ela fala exatamente as mesmas palavras do vídeo original, em inglês americano neutro, com voz feminina natural e sotaque americano, como se estivesse gravando no celular.
Mantenha exatamente o formato 9:16 e a mesma duração.
```

**Sem áudio**
```
Edite o vídeo: troque a pessoa do vídeo pela pessoa da imagem e mantenha todo o resto igual: cenário, luz, enquadramento, gestos, objetos na mão, câmera e tempo.
Mantenha a pessoa em silêncio: sem fala, sem voz, sem mexer a boca e sem nenhum áudio além do som ambiente. Só os gestos e as expressões.
Mantenha exatamente o formato 9:16 e a mesma duração.
```

**Sem áudio com fala nova?** Não existe: no modo sem áudio, a mensagem vai no texto na tela abaixo.

## Texto na tela (modo Sem áudio) — modelo de 30 s

| Tempo | Cartela (PT-BR) | Cartela (EN) |
|---|---|---|
| 0–3 s | "Parei de fazer isso" | "Stop doing this" |
| 3–8 s | "Era o jeito errado" | "I was doing it wrong" |
| 8–14 s | "Até testar esse" | "Until I tried this" |
| 14–20 s | "[resultado/prova real]" | "[real proof]" |
| 20–25 s | "[nome do produto]" | "[product name]" |
| 25–30 s | "Link na bio" | "Link in bio" |

Regras: uma ideia por cartela, texto grande (nunca menor que 1/6 da altura), dentro da zona segura (fora do topo e da base onde ficam os botões), contraste alto e a mesma fonte nos 30 s.

## Critérios de aceite por opção

- [ ] Com áudio: fala confere com o roteiro, lip-sync natural e sotaque do idioma escolhido.
- [ ] Sem áudio: nenhuma fala ou voz no vídeo; o texto na tela conta a história sozinho (e funciona no mudo).
- [ ] Idioma: roteiro, ganchos, texto na tela, legenda, CTA e texto de publicação todos no idioma escolhido (sem misturar).
- [ ] O prompt final enviado ao gerador tem a trava de idioma/áudio certa (`--dry-run` mostra o prompt final).
