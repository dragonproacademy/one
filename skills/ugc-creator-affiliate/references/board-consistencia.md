# Board de consistência com o JSON (personagem travado)

O JSON `assets/character_sheet_ugc_tiktok_shop.json` é a fonte única do personagem. Ele define os slots (idade, etnia/aparência, cabelo, pele, maquiagem, corpo, roupa, acessórios) e o `prompt_compilado` que gera **uma folha de referência** em 6 painéis. A partir da foto do lead, você preenche os slots e gera o board com o **rosto do lead travado**; depois, cada vídeo ou foto nova usa um ângulo do board como referência e troca **só cenário, produto ou roupa**.

## Fluxo

1. **Copie o JSON** para `projetos/<cliente>-<produto>/character_sheet.json`.
2. **Descreva o lead** com o prompt reverso (`references/prompts-imagem-video.md`, seção 1). Extraia os valores dos slots:
   - `AGE_ADULT`: ex. `adult woman, about 24 years old`
   - `ETHNICITY_LOOK`: aparência (sem citar celebridade nem nome de pessoa real)
   - `HAIR`: cor, textura, comprimento, franja/risca
   - `SKIN`: tom e textura natural
   - `MAKEUP`: maquiagem do dia a dia
   - `BODY`: tipo físico e altura aproximada
   - `OUTFIT_TOP` / `OUTFIT_BOTTOM` / `OUTFIT_SHOES`: roupa base (ou a peça vendida, se for produto vestível)
   - `ACCESSORIES`: brincos, colar, pulseira, unhas
3. **Monte o prompt** com o script (stdlib, sem dependências):
   ```bash
   python3 scripts/board_prompt.py \
     --set AGE_ADULT="adult woman, about 26 years old" \
     --set HAIR="long wavy chestnut-brown hair, side part" \
     --set SKIN="light-medium skin, natural texture, visible pores" \
     --set BODY="slim, balanced proportions, about 168 cm tall" \
     --set OUTFIT_TOP="white fitted t-shirt" \
     --set OUTFIT_BOTTOM="light blue jeans" \
     --set OUTFIT_SHOES="white sneakers" \
     --set ACCESSORIES="thin gold necklace, natural nails" \
     --lead-photo /caminho/foto-do-lead.jpg \
     --out projetos/cliente-produto/prompts/board_prompt.txt
   ```
   `--lead-photo` adiciona o bloco de trava de identidade e anexa o caminho da foto. Também aceita `--slots meu_slots.json` (arquivo com overrides) e `--out-json character_sheet.json` (salva o JSON já preenchido).
4. **Gere o board** (aspecto 3:2, paisagem, 3072×2048 ou 2K+):
   - com API: `GEMINI_API_KEY=... python3 scripts/gen_image.py --prompt-file prompts/board_prompt.txt --ref /caminho/foto-do-lead.jpg --aspect 3:2 --out board/folha.png` (o `--ref` manda a foto do lead como imagem de referência, para o rosto ser o mesmo);
   - manual: cole o prompt no Nano Banana/Gemini (com a foto do lead anexada), GPT-Image, Flux, Midjourney ou Seedream.
   - **Importante:** o board serve para travar identidade; o rosto em todos os painéis tem que ser o do lead da foto. Se o gerador não aceitar imagem de referência, gere com o prompt e confira rosto a rosto; se divergir, regenere ou use o modo de edição/variação de personagem da ferramenta.
5. **Recorte os ângulos** que interessam (frente corpo inteiro, close frontal, 3/4 esquerda, 3/4 direita, perfil, costas, selfie falando…) e salve em `board/`. Os rótulos podem sair tortos: gere com `labels_in_image: false` e adicione os rótulos depois se precisar; o board funciona como referência mesmo com rótulo torto.
6. **Cada cena nova:** use **um** ângulo do board como referência de identidade + foto do produto + cenário novo → frame 9:16 → vídeo. Nunca anime o board inteiro.

## Regras de consistência (o que mantém sendo a mesma pessoa)

1. **Um ângulo por cena** — não misture dois boards nem dois ângulos no mesmo prompt.
2. Mantenha rosto, cabelo e luz neutra iguais; **troque só cenário, produto, ação ou roupa**.
3. Gere primeiro o **frame inicial 9:16** a partir do ângulo; só depois anime (image-to-video).
4. Os recortes do board servem como **referência de identidade**, não como frame final em alta. Para frame inicial em alta, use o ângulo recortado + cena nova, ou uma foto-mãe 1080×1920.
5. Para cada produto novo, troque apenas os slots de roupa (`OUTFIT_*`) se for vestível; rosto e cabelo ficam intactos. Guarde sempre as mesmas imagens de referência salvas.
6. Texto pequeno em gerador de imagem sai errado: `labels_in_image: false` + rótulos no Canva/Photoshop quando precisar.
7. Painel pequeno = rosto com menos detalhe = mais deriva. Gere em 2K+.

## Slots do JSON (o que cada um controla)

| Slot | Controla | Dica |
|---|---|---|
| `AGE_ADULT` | idade adulta | sempre "adult woman/man", nunca aparência infantil |
| `ETHNICITY_LOOK` | aparência/etnia | descreva traços, não nomes de pessoas |
| `HAIR` | cabelo | cor, textura, comprimento, franja — igual em todo prompt |
| `SKIN` | pele | tom + textura natural ("visible pores, no retouching") |
| `MAKEUP` | maquiagem | "natural everyday makeup" se não houver detalhe |
| `BODY` | corpo e altura | proporções e altura aproximada |
| `OUTFIT_TOP` / `OUTFIT_BOTTOM` / `OUTFIT_SHOES` | roupa base ou peça vendida | troque só aqui para produto vestível |
| `ACCESSORIES` | acessórios e unhas | unhas e pulseira importam em UGC de mãos |
| `ON_PRODUCT_SWAP` | instrução (não é placeholder) | explica a troca de roupa para produto vestível |

Chaves do JSON: `_instrucoes_de_uso`, `slots`, `character_sheet_prompt` (com `prompt_compilado` e `negative_prompt`), `tiktok_shop_checklist`. O `prompt_compilado` usa placeholders `{{SLOT}}`; o `board_prompt.py` substitui todos e falha se faltar algum.

## Tabela de ângulos: qual usar em cada momento

| Momento do vídeo | Ângulo do board |
|---|---|
| Hook falando pra câmera | selfie falando (frente, celular na mão) |
| Close de reação / cheirar o cabelo / textura | close do rosto |
| Mostrar o produto ao lado do rosto | 3/4 esquerda ou 3/4 direita |
| Antes/depois (cabelo, pele, roupa) | perfil esquerdo / perfil direito |
| Aplicando o produto, olhando pra baixo | olhando para baixo |
| CTA final sorrindo | frente sorrindo |
| Look completo / provador | frente neutra corpo inteiro e frente sorrindo |
| Mostrar comprimento do cabelo / costas | costas |
| Entrada andando / transição | andando |
| Conversa sentada, review calmo | sentada |

Exemplos visuais em `assets/exemplo-board/` (`00-guia-board-rosto.png`, `00-guia-board-corpo-completo.png`, `03-foto-mae-1080x1920.webp`).

## Troca rápida de produto (mesma criadora, oferta nova)

Mantenha cenário + ângulo + ação e troque só o produto e a primeira frase do gancho:

```
Same woman as the reference image, identical face, [HAIR], [OUTFIT_TOP], [OUTFIT_BOTTOM].
[CENÁRIO: bright bathroom, natural window light]. She [AÇÃO: holds the product next to her face and smiles at the camera].
Vertical 9:16, realistic UGC selfie style, natural skin texture, no text, no watermark.
```

## Conformidade (TikTok Shop / Meta)

- A modelo é virtual ou o lead autorizado: nunca nome nem aparência de pessoa real/celebridade sem autorização por escrito.
- Marque o conteúdo como gerado por IA ao publicar (TikTok e Meta).
- Mostre a peça fiel ao produto real (cor, caimento, tecido).
- Se usar a mesma modelo em vários vídeos, mantenha sempre as mesmas imagens de referência salvas.
- A personagem apresenta o produto; não inventa depoimento nem resultado.
