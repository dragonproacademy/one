# Arsenal gringa — verificado 2026-12-30

## WhatsApp que vende (primeiro)
- Evolution API: gateway open source mais amplo, Baileys ou Meta Cloud API na mesma interface, multi-instância, webhook, n8n, Chatwoot, Typebot, Dify, OpenAI. Precisa Postgres/MySQL + Redis. Rota não oficial pode banir: aquecer número, limite, opt-out.
- WAHA: HTTP API Apache-2.0, 3 motores WEBJS/NOWEB/GOWS, Docker, MCP embutido, sessões ilimitadas.
- Baileys: biblioteca WhatsApp Web socket, base de vários gateways, pra quem programa o próprio servidor.
- Meta WhatsApp Cloud API: rota oficial, template aprovado, janela 24h, custo por conversa. Pra cliente grande e número que não pode cair.
- Chatwoot: caixa de entrada humana, humano assume quando IA trava.
- Typebot: funil conversacional visual dentro do WhatsApp.

## Cérebro / agentes
- Muse, Claude, Grok, GPT, Gemini: cérebro trocável via API/MCP, nunca preso num só.
- MCP (Model Context Protocol): padrão agente-ferramenta, Anthropic. Expor sistema via MCP = qualquer agente usa.
- LangGraph: agente com estado em produção, MIT, checkpoint, humano no meio.
- CrewAI: time de agentes por papel, MIT, rápido pra demo e operação.
- Dify / Langflow: construtor visual de agente e workflow, bom pra cliente leigo.
- Activepieces: automação open source com agentes e MCPs, alternativa n8n.
- n8n: 214k estrelas, nó WhatsApp Business, IA nativa.

## Banco de dados / memória
- Postgres + pgvector (Supabase ou Neon): um banco só pra cliente, conversa, venda e memória da IA. Supabase soma auth, storage, realtime, RLS por cliente. Escolha padrão.
- Qdrant: vetor dedicado open source Apache-2.0, free cloud 1GB RAM/4GB, self-host Docker. Quando memória cresce.
- Redis: fila, trava de envio, cache, sessão. BullMQ pra fila de mensagem com ritmo anti-ban.
- Mem0 / Letta / Zep-Graphiti: memória de agente pronta, fato que muda sem apagar história.
- SQLite: protótipo local, nunca produção multi-cliente.

## Hospedagem simples
- VPS Docker Compose: n8n + Evolution/WAHA + Postgres + Redis + Chatwoot numa caixa só. Backup diário, domínio com HTTPS, chave no cofre.
- Railway/Render/Hetzner: subir rápido, custo previsível, sair quando quiser.
- Regra: 1 cliente piloto = 1 instância isolada. Nunca misturar chave e conversa de cliente.

## Entrega completa de cada automação (kit)
1. Workflow pronto auditado
2. Guia de instalação método 12, passo a passo, onde clica
3. Guia de hospedagem e custo mensal estimado com fonte
4. Estratégia Brain Audit: dor, cliente, oferta, objeção, garantia
5. Como encaixa no funil e como vira dinheiro, com conta de exemplo marcada como exemplo
6. Insights: onde aplicar, o que melhorar, quanto pode render em cenário, nunca promessa
7. Placar de 7 dias: entrou, respondeu, reunião, venda
8. Segurança: limite, opt-out, humano aprova, botão parar
