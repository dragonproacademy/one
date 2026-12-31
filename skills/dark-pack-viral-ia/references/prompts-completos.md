# Prompts completos do Dark Pack v2 — biblioteca própria, em português

Biblioteca dos 70 formatos, todos no padrão v2: bloco fixo repetido palavra por palavra, assinatura visual, uma ação só por clipe, cenário único, câmera/luz definidos, tempos de cena, capa com frase curta e lista do que evitar. Tudo original nosso, sem personagem/marca/rosto alheio, sem promessa de ganho ou cura. Legenda entra na edição, nunca queimada.

Este arquivo guarda o padrão comum e o índice. O prompt de cada formato (bloco fixo, cena, fala/duração, gancho, capa e o que evitar de específico) fica nos arquivos de detalhe listados no fim — abrir só o arquivo do formato escolhido.

## Padrão comum dos 70 formatos

Regra de fala geral: 10s ≈ 25 palavras, 30s ≈ 75, 60s ≈ 150. Gancho 0–3s sempre.

**Bloco fixo:** repetir o bloco do formato palavra por palavra em toda cena, acrescentando o fecho comum: `; sem texto na imagem, vertical 9:16`.

**Cena:** montar assim, trocando os campos pelos do formato escolhido:

```
[bloco fixo completo] em [campo Cena do formato], câmera fixa na altura dos olhos (ou macro/de cima quando o formato pede), luz quente e igual em todas as cenas, vertical 9:16, sem legenda queimada
```

Quando o campo Cena do formato pede movimento de câmera (passeio, órbita, afastamento) ou luz própria (pôr do sol, chuva, mudança de clima no Relight), esse pedido vale no lugar do "câmera fixa" e da luz igual do molde.

**Tempos:** gancho 0–3s → desenvolvimento (uma ação por clipe de 5–10s) → reação/virada → frase ou imagem final repetível.

**Capa:** personagem/objeto olhando pra câmera + assinatura visual visível + as palavras de capa do formato.

**Evitar sempre, além do específico de cada formato:** trocar assinatura/cenário no meio, duas ações no mesmo clipe, texto queimado.

## Índice dos formatos

- **AI Shorts (1–8):** 1. Pixel Science · 2. História Narrada (Zelva) · 3. Mini Kittens · 4. Vertical Sprint · 5. Lava Drop · 6. Funny Animal Stunts · 7. POV Water Slide · 8. Pet Comedy
- **Cinematic / consistência (9–13):** 9. Cast Swap (só elenco próprio) · 10. Studio de Cena (modelo que o usuário usa) · 11. Frame Match · 12. Image Recreation · 13. Character Sheet Master
- **ASMR (14–18):** 14. Macro ASMR · 15. Slime Face · 16. Doodle ASMR · 17. Hydraulic Press · 18. ASMR Mouth Eating
- **YouTube Automation / estilos (19–26):** 19. Low Poly PS1 · 20. PS2 Style · 21. Retro Toons 1930 · 22. Comic Studio · 23. Anime Studio · 24. 2D Cartoon · 25. Painterly 3D · 26. Break The Screen
- **Advertisement / venda (27–31):** 27. Object Talk (Objeto/Produto Falante) · 28. Brand Cartoon (Mascote de Marca) · 29. Skeleton Shorts (Skeleton Falante) · 30. Viral Stage · 31. PS2 Brand Promo
- **Animals & Pets (32–37):** 32. Dancing Pet · 33. Animal Diving · 34. Podcast Animal · 35. X-Ray Animal · 36. Micro Camera Animal · 37. Dragon Ride POV
- **DIY & Crafts (38–44):** 38. Cardboard Crafts · 39. Woodcraft · 40. Fruitcraft · 41. Fruit Mold · 42. Mechanical Toy · 43. Topiary · 44. Handcraft Designs
- **Oddly Satisfying (45–50):** 45. Room Glow Up · 46. Floor Transformation · 47. Restoration Timelapse · 48. Rust Removal · 49. Macro ASMR Satisfying · 50. Hydraulic Press Satisfying
- **Loja — formatos extras (51–70):** 51. Fruit Slicer · 52. Food Eating Itself · 53. Fruit Movie · 54. Fruit Avatar · 55. Matchstick Shorts · 56. Claymation · 57. Blocky World (blocos próprio) · 58. 3D Stickman · 59. Personagem Genérico (traço simples) · 60. Magic Tricks · 61. Giant Cam · 62. Dream Drive · 63. Car Evolution · 64. Every Explained · 65. Guru Short Maker · 66. Mini Rescue · 67. Paper Explainer · 68. Poly Skit · 69. Environment Maker · 70. Relight

## Detail Files

- `references/prompts-01-18-shorts-cinematic-asmr.md` — prompts completos dos formatos 1–18 (AI Shorts, Cinematic/consistência, ASMR); abrir com `muse.read` quando o formato escolhido estiver nesse intervalo.
- `references/prompts-19-31-estilos-venda.md` — prompts completos dos formatos 19–31 (YouTube Automation/estilos, Advertisement/venda); abrir com `muse.read` quando o formato escolhido estiver nesse intervalo.
- `references/prompts-32-50-animais-diy-satisfying.md` — prompts completos dos formatos 32–50 (Animals & Pets, DIY & Crafts, Oddly Satisfying); abrir com `muse.read` quando o formato escolhido estiver nesse intervalo.
- `references/prompts-51-70-loja-extras.md` — prompts completos dos formatos 51–70 (Loja, formatos extras); abrir com `muse.read` quando o formato escolhido estiver nesse intervalo.
