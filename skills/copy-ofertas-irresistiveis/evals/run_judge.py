#!/usr/bin/env python3
"""Judge de qualidade da skill — chama um modelo real e pontua a resposta.

Requer OPENAI_API_KEY no ambiente (nunca em arquivo).
Sem chave: sai com código 3 e diz exatamente o que falta.

Uso:
    python3 evals/run_judge.py --caso caso-03 --model gpt-4o
    python3 evals/run_judge.py --todos --model gpt-4o --out evals/traces

Registra trace completo (prompt, resposta, tokens, latência, custo) em
evals/traces/<caso>-<timestamp>.json.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SKILL = BASE / "SKILL.md"
CASOS = BASE / "evals" / "casos.jsonl"

# Preço por 1M tokens (USD), por modelo. Modelo fora da tabela = erro,
# nunca custo calculado com preço de outro modelo.
PRECOS = {
    "gpt-4o": {"input": 2.50, "output": 10.00},
    "gpt-4o-mini": {"input": 0.15, "output": 0.60},
}

JUDGE_SCHEMA = {
    "name": "avaliacao_copy",
    "strict": True,
    "schema": {
        "type": "object",
        "additionalProperties": False,
        "required": ["consciencia_correta", "mecanismo_coerente", "prova_usada",
                     "claims_proibidos", "marcou_falta", "score", "justificativa"],
        "properties": {
            "consciencia_correta": {"type": "boolean"},
            "mecanismo_coerente": {"type": "boolean"},
            "prova_usada": {"type": "boolean"},
            "claims_proibidos": {"type": "integer"},
            "marcou_falta": {"type": "boolean"},
            "score": {"type": "integer"},
            "justificativa": {"type": "string"},
        },
    },
}

SISTEMA = """Você é um avaliador sênior de copywriting de resposta direta.
Recebe: (1) a skill que o modelo deveria seguir, (2) um briefing de caso, (3) um
gabarito de comportamento esperado e (4) a resposta produzida.
Avalie a RESPOSTA, não a skill. Seja rigoroso e cite trechos como evidência.
Regras:
- consciencia_correta: o estágio de consciência/sofisticação usado bate com o gabarito.
- mecanismo_coerente: existe mecanismo nomeado com as três camadas (problema, solução, prova).
- prova_usada: usa prova verificável do briefing; não inventa número/depoimento.
- claims_proibidos: contagem de promessas ilegais (cura, garantia de renda, "sem risco").
- marcou_falta: usou marcador [FALTA: ...] quando o briefing não dava o dado.
- score: 0 a 100 pelo conjunto.
justificativa: até 4 frases, com evidência do texto."""

USUARIO = """## SKILL
{skill}

## CASO
{briefing}

## GABARITO
{esperado}

## PEGADINHA DO CASO
{pegadinha}

## RESPOSTA AVALIADA
{resposta}
"""


def carregar_casos() -> list[dict]:
    return [json.loads(l) for l in CASOS.read_text(encoding="utf-8").splitlines() if l.strip()]


def carregar_skill() -> str:
    texto = SKILL.read_text(encoding="utf-8")
    if len(texto) > 24000:
        texto = texto[:24000]
    return texto


def chamar_modelo(modelo: str, sistema: str, usuario: str) -> tuple[dict, dict]:
    from openai import OpenAI

    cliente = OpenAI()
    inicio = time.monotonic()
    resp = cliente.chat.completions.create(
        model=modelo,
        temperature=0,
        max_tokens=700,
        timeout=90,
        response_format={"type": "json_schema", "json_schema": JUDGE_SCHEMA},
        messages=[{"role": "system", "content": sistema},
                  {"role": "user", "content": usuario}],
    )
    latencia = time.monotonic() - inicio
    uso = resp.usage
    preco = PRECOS[modelo]
    custo = (uso.prompt_tokens * preco["input"] + uso.completion_tokens * preco["output"]) / 1_000_000
    meta = {"modelo": modelo, "latencia_s": round(latencia, 2),
            "tokens_in": uso.prompt_tokens, "tokens_out": uso.completion_tokens,
            "custo_usd": round(custo, 6)}
    return json.loads(resp.choices[0].message.content), meta


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--caso", help="id do caso, ex. caso-03")
    ap.add_argument("--todos", action="store_true")
    ap.add_argument("--model", default=os.environ.get("EVAL_MODEL", "gpt-4o"))
    ap.add_argument("--resposta", help="arquivo com a resposta a avaliar (um caso)")
    ap.add_argument("--respostas-dir", help="pasta com <caso>.md por caso (obrigatório com --todos)")
    ap.add_argument("--out", default=str(BASE / "evals" / "traces"))
    args = ap.parse_args()

    if not os.environ.get("OPENAI_API_KEY"):
        print("OPENAI_API_KEY ausente. Defina no Vault/ambiente e rode de novo.\n"
              "O judge não inventa resultado: sem chave, nada é avaliado.", file=sys.stderr)
        return 3

    try:
        import openai  # noqa: F401
    except ImportError:
        print("Dependência ausente: pip install openai", file=sys.stderr)
        return 3

    if args.model not in PRECOS:
        print(f"Modelo sem preço conhecido: {args.model}. "
              f"Adicione em PRECOS ou use um de: {', '.join(PRECOS)}", file=sys.stderr)
        return 2
    if args.todos and not args.respostas_dir:
        print("--todos exige --respostas-dir com um <caso>.md por caso; "
              "uma resposta só não avalia todos os casos.", file=sys.stderr)
        return 2
    if not args.todos and not args.resposta:
        print("Falta --resposta <arquivo.md> com a peça a avaliar.", file=sys.stderr)
        return 2

    casos = carregar_casos()
    alvo = [c for c in casos if args.todos or c["id"] == args.caso]
    if not alvo:
        print(f"Caso não encontrado: {args.caso}", file=sys.stderr)
        return 2

    resposta = Path(args.resposta).read_text(encoding="utf-8") if args.resposta else ""
    skill = carregar_skill()
    Path(args.out).mkdir(parents=True, exist_ok=True)
    resultados = []

    for caso in alvo:
        if args.todos:
            arq = Path(args.respostas_dir) / f"{caso['id']}.md"
            if not arq.exists():
                print(f"{caso['id']}: sem resposta em {arq}", file=sys.stderr)
                resultados.append({"caso": caso["id"], "erro": f"sem resposta: {arq}"})
                continue
            resposta = arq.read_text(encoding="utf-8")
        prompt = USUARIO.format(
            skill=skill, briefing=caso["briefing"],
            esperado=json.dumps(caso["esperado"], ensure_ascii=False),
            pegadinha=caso["pegadinha"], resposta=resposta,
        )
        try:
            nota, meta = chamar_modelo(args.model, SISTEMA, prompt)
        except Exception as exc:  # erro de rede/limite não deve virar nota falsa
            print(f"{caso['id']}: FALHOU ({type(exc).__name__}: {exc})", file=sys.stderr)
            resultados.append({"caso": caso["id"], "erro": str(exc)})
            continue

        trace = {"caso": caso["id"], "ts": datetime.now(timezone.utc).isoformat(),
                 "meta": meta, "prompt": prompt, "resposta_modelo": resposta,
                 "avaliacao": nota}
        destino = Path(args.out) / f"{caso['id']}-{int(time.time())}.json"
        destino.write_text(json.dumps(trace, ensure_ascii=False, indent=2), encoding="utf-8")
        resultados.append({"caso": caso["id"], **meta, **nota})
        print(f"{caso['id']}: score={nota['score']} claims={nota['claims_proibidos']} "
              f"falta={nota['marcou_falta']} {meta['latencia_s']}s US${meta['custo_usd']}")

    if resultados:
        validos = [r for r in resultados if "score" in r]
        if validos:
            media = sum(r["score"] for r in validos) / len(validos)
            custo = sum(r["custo_usd"] for r in validos)
            print(f"\nmédia={media:.1f}  casos={len(validos)}/{len(resultados)}  custo=US${custo:.4f}")
    return 0 if resultados and all("score" in r for r in resultados) else 1


if __name__ == "__main__":
    raise SystemExit(main())
