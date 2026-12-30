---
name: video-pro
description: "Cuida da parte técnica do vídeo profissional: codecs, compressão, proporções de tela e especificações de entrega. Use quando a pessoa quiser comprimir vídeo, escolher as configurações de exportação, preparar para YouTube, Reels ou cliente, ou resolver problema de qualidade e tamanho de arquivo."
category: media
---

# Vídeo profissional

> Adaptação em português de "video-pro" (crédito e licença em CREDITOS.txt).

## Visão geral

Vídeo é a mídia mais pesada, tanto na técnica quanto na logística. Lidar com vídeo de forma profissional é entender codecs e containers, as trocas da compressão, as proporções de tela de cada plataforma e as especificações de entrega que evitam rejeição. Esta skill cobre o caminho técnico, da entrada até a entrega, e complementa o lado criativo da edição.

Como aplicar: a pessoa descreve o vídeo (de onde veio, duração, onde vai ser postado). Você indica as configurações, explica o motivo de cada uma em linguagem simples e fecha com uma lista de conferência.

## Quando usar

- Escolher codecs, containers e configurações de exportação
- Comprimir vídeo para web, redes sociais ou streaming
- Converter entre formatos e taxas de quadros
- Preparar entregas conforme a especificação da plataforma (YouTube, TV, cliente)
- Resolver problemas de reprodução, qualidade ou tamanho de arquivo

## Conceitos principais

- **Codec x container.** O container (MP4, MOV, MKV) é a caixa. O codec (H.264, H.265/HEVC, VP9, AV1) é a compressão. MP4 com H.264 é a combinação universal de entrega. ProRes e DNxHR são formatos intermediários de edição (arquivos enormes, sem perda entre gerações).
- **O triângulo da qualidade.** Qualidade, tamanho do arquivo e tempo de conversão: escolha dois. O H.264 é rápido e universal. O H.265 reduz o arquivo pela metade, mas converte mais devagar e toca em menos aparelhos antigos. O AV1 é o futuro, mas ainda é pesado para converter.
- **A taxa de bits é o controle real.** Na entrega, a taxa pesa mais que o codec: o YouTube em 1080p fica em torno de 8 a 12 Mbps e em 4K, de 35 a 45 Mbps. Qualidade constante (CRF de 18 a 23 no H.264) vence taxa fixa na maioria dos usos, porque gasta bits onde precisa.
- **Taxas de quadros e padrões.** 24 fps (cinema), 30 fps (padrão de TV nos EUA e das redes sociais), 25 fps (regiões PAL), 60 fps (esporte, jogos, movimento suave). Siga a especificação da entrega: converter a taxa de quadros causa tremida ou exige interpolação.
- **Proporção por plataforma.** 16:9 (YouTube, horizontal), 9:16 (Reels, Shorts, TikTok), 1:1 (post do feed), 4:5 (retrato no Instagram). Grave e enquadre para a proporção principal e reenquadre para as outras, em vez de só cortar o centro.
- **Master e proxies.** Guarde um master de alta qualidade (ProRes, DNxHR ou H.264 de taxa alta). Edite com proxies (cópias leves) para a linha do tempo fluir e volte ao arquivo original na exportação. Nunca entregue o proxy.

## Fluxo prático

1. **Conheça a especificação de entrega.** Plataforma, resolução, codec, tamanho máximo, proporção, taxa de quadros e áudio. YouTube, emissoras e clientes publicam as regras: leia antes de exportar.
2. **Organize a entrada.** Estrutura de pastas consistente, nomes de arquivo descritivos e backup dos originais antes de qualquer conversão. Confira a integridade dos arquivos transferidos (teste a reprodução e veja as durações).
3. **Escolha o codec de edição.** Converta os originais da câmera para um formato de edição leve se o codec original for pesado (H.265, RAW). Gere proxies para linhas do tempo em 4K ou mais.
4. **Exporte com intenção.** Combine a linha do tempo com a entrega: resolução, taxa de quadros (sem conversões à toa), codec conforme a especificação e CRF ou taxa de bits conforme a qualidade desejada. Use duas passadas para alvos de taxa fixa.
5. **Trate o áudio direito.** 48 kHz é o padrão para vídeo, AAC de 192 a 320 kbps na entrega e volume normalizado (YouTube em torno de -14 LUFS, emissoras costumam pedir -24 LUFS). Áudio estourado é a forma mais rápida de soar amador.
6. **Confira a exportação.** Assista do começo ao fim, de preferência no aparelho de destino. Veja a sincronia do áudio, quadros perdidos, proporção correta (sem esticar nem tarjas pretas, a menos que seja intencional) e legendas queimadas ou em arquivo separado, conforme o pedido.
7. **Entregue e arquive.** Nomeie conforme o padrão do cliente e use checksums em transferências grandes. Arquive o projeto, os masters e as exportações: armazenamento é barato, refilmar não.

## Erros comuns

- **Conversão errada de taxa de quadros.** Linha do tempo de 24 fps exportada em 30 fps (ou o contrário) sem o tratamento certo causa tremida. Decida a taxa na criação do projeto, não na exportação.
- **Compressão demais.** Passar fome na taxa de bits gera blocos e borrão, principalmente em cenas escuras e com movimento rápido. Na dúvida, aumente a taxa: armazenamento custa menos que refilmar.
- **Áudio como detalhe final.** Vídeo ótimo com som estourado, com zumbido ou com níveis muito diferentes. Monitore com fones, normalize o volume e nunca deixe os picos chegarem a 0 dBFS.
- **Esticar a proporção.** Vídeo achatado ou esticado por proporção de pixel errada. Teste: os círculos parecem círculos? Corrija pela interpretação certa, não a olho.
- **Sem backup dos originais.** Converter por cima da única cópia ou apagar os originais depois de criar os proxies. Os originais são insubstituíveis: arquive antes de qualquer outra coisa.
- **Ignorar a recompressão da plataforma.** Enviar um arquivo de 50 Mbps para uma plataforma que recomprime para 8 Mbps de qualquer jeito. Envie um pouco acima da qualidade-alvo da plataforma: arquivos gigantes só desperdiçam tempo de envio.

---

## Sobre esta adaptação

Skill original de colaboradores do awesome-muse-skills. Adaptação em português por Matheus Celtic, da **Criadores IA**, a comunidade que ensina a fazer vídeos com IA e a crescer canais no YouTube. Página desta skill: https://matheusceltic.com/muse/skills/comprimir-video-com-ia/ · Criadores IA: https://matheusceltic.com/criadoresia/
