# Agentes de IA e automação conversacional

Tese: automação em retenção não é disparar mensagem em massa. É **detectar um sinal, decidir uma ação, personalizar a mensagem com o histórico e saber a hora de chamar um humano.**

## 1. Arquitetura mínima

```
[Evento] → [Regra/Modelo] → [Decisão] → [Mensagem] → [Resposta] → [Handoff ou próximo passo]
   fonte        score          playbook     canal        leitura        dono + registro
```

Sem os cinco elos, é campanha. Com os cinco, é operação.

## 2. Gatilhos (por evento, não por calendário)

| Gatilho | Sinal | Ação | Janela |
|---|---|---|---|
| Ativação travada | marco de valor não concluído | ajuda no passo exato que travou | 24–72h |
| Queda de uso | −40% em 14 dias vs média da conta | check-in com dado, não "sentimos sua falta" | 48h |
| Campeão saiu | contato-chave inativo/desligado | mapa de stakeholders + reunião de valor | 7 dias |
| Ticket crítico | severidade alta ou reincidência | acompanhamento humano + prazo | imediato |
| Limite atingido | uso em 80–100% do plano | conversa de expansão com prova | 7 dias |
| Resultado atingido | marco de sucesso concluído | celebração + pedido de indicação | 1–3 dias |
| Renovação próxima | 90 dias do fim | revisão de valor agendada | 90 dias |
| Silêncio | 2+ toques sem resposta | mudar canal, não repetir mensagem | 14 dias |

Regra: **um gatilho, um dono, um canal dominante, um objetivo mensurável.** Três gatilhos no mesmo dia é spam com boa intenção.

## 3. Personalização com contexto real

O agente só pode usar: dados da conta, uso, histórico de suporte, resultado acordado, interações anteriores e preferências declaradas. Nunca inventar fato sobre o cliente.

Estrutura de contexto (mínimo):
```json
{
  "conta": {"nome": "", "segmento": "", "plano": "", "mrr": 0, "tempo_de_casa_dias": 0},
  "resultado_acordado": {"metrica": "", "meta": "", "atual": ""},
  "uso": {"ultimo_evento": "", "queda_pct_14d": 0, "marco_ativacao": "pendente"},
  "relacionamento": {"campeao_ativo": true, "ultimo_contato": "", "tom": "neutro"},
  "restricoes": {"consentimento": true, "frequencia_max_semana": 2, "nao_mencionar": []}
}
```

## 4. Anatomia da mensagem

1. **Contexto específico** (o que mudou, com número).
2. **Valor** (o que o cliente ganha ao agir).
3. **Um** próximo passo de baixo esforço.
4. **Saída fácil** ("se preferir, respondo com X" / opt-out).

Limite: 60 palavras em WhatsApp, 90 em e-mail. Sem "espero que esteja bem", sem "passando para saber se está tudo ok".

Exemplo ruim: "Olá! Tudo bem? Sentimos sua falta no sistema. Podemos conversar?"
Exemplo bom: "Ana, seu time parou de emitir relatórios em 12/11 — eram 34/semana. O bloqueio costuma ser a permissão do financeiro. Quer que eu libere em 5 min?"

## 5. Canais e regras de conformidade (Brasil)

- **WhatsApp Business API:** exige opt-in, mensagens template aprovadas fora da janela de atendimento, e respeito à janela de 24h para conversa livre. Não use número pessoal para disparo em massa.
- **E-mail:** base legal e opt-out visível em toda mensagem (LGPD, art. 18).
- **LGPD:** registre finalidade, base legal, origem do consentimento e mecanismo de exclusão; dado de saúde/financeiro é sensível — não use em copy sem necessidade.
- **Frequência:** teto por conta e por semana; priorize o sinal mais forte quando houver conflito.
- **Não faça:** mensagem em nome de pessoa que não autorizou, urgência falsa, desconto-surpresa para reter, contato após pedido de descadastro.

## 6. Handoff humano — quando a IA para

Escalone imediatamente quando:
1. Cliente pede cancelamento ou cita concorrente com intenção de troca.
2. Reclamação grave, jurídica ou sobre dados.
3. Negociação de preço, contrato ou expansão acima do limite definido.
4. Tom emocional negativo persistente após 2 respostas.
5. Dúvida técnica que o agente não consegue responder com fonte.
6. Conta estratégica (por ARR ou reputação).

Handoff com contexto pronto: resumo de 5 linhas, histórico relevante, próximo passo sugerido, dono e prazo. Handoff sem contexto é reinício de conversa — e o cliente conta isso duas vezes.

## 7. Qualidade e avaliação

Métricas do agente (não confunda com métricas de retenção):
- Taxa de resposta e de avanço (próximo passo concluído).
- Precisão factual (amostra auditada: a mensagem cita dado correto?).
- Taxa de escalonamento correto (escalou quando devia / não escalou).
- Reclamação e opt-out por 1.000 mensagens.
- Tempo até o primeiro valor na coorte atendida pelo agente vs controle.

Avaliação: 30 conversas por semana auditadas por humano, com rubrica de 1–5 em contexto, precisão, tom e próximo passo. Sem rubrica, "parece bom" não é avaliação.

## 8. Experimento antes de escalar

- Hipótese escrita, métrica primária, amostra mínima, janela fixa, sem espiar.
- Bucketing determinístico por `conta_id` (hash), exposição logada uma vez.
- Métrica primária: avanço no playbook (não abertura de mensagem).
- Métrica de guarda: reclamação, opt-out, NPS da coorte.

## 9. Exemplo de instrução para o agente (system prompt enxuto)

```
Você é o assistente de sucesso do cliente da [empresa].
Objetivo: fazer o cliente concluir [marco de valor] sem abrir ticket.
Regras: use apenas os dados fornecidos; nunca invente número; máx. 60 palavras;
um único CTA; se o cliente citar cancelamento, preço ou dado pessoal, escale para humano;
não prometa prazo que não esteja na lista de prazos aprovados.
Saída: {"mensagem": "", "canal": "", "proximo_passo": "", "escalar": false, "motivo": ""}
```

## 10. Regras destiladas (SE/ENTÃO)

1. SE a mensagem começa com "tudo bem?" ENTÃO reescreva com o dado que motivou o contato.
2. SE o cliente não deu opt-in ENTÃO não envie; registre a origem do contato.
3. SE o agente não tem o dado do cliente no contexto ENTÃO ele não deve personalizar — deve perguntar ou escalar.
4. SE a conta está em risco alto ENTÃO o canal é humano, não automático.
5. SE o playbook não tem métrica de avanço ENTÃO é disparo, não automação.
6. SE o escalonamento não chega com contexto ENTÃO o cliente repete a história e a confiança cai.
7. SE a automação cresce e o opt-out cresce junto ENTÃO o ganho é aparente.
8. SE o modelo alucina um número ENTÃO o guardrail é ausência de dado, não "tom mais cuidadoso".
