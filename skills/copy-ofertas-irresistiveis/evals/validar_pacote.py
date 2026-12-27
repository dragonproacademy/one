#!/usr/bin/env python3
"""Valida a integridade do pacote da skill (sem rede, sem modelo).

Checa: frontmatter, links internos, cobertura dos autores, arquivos vazios,
placeholders esquecidos e presença dos frameworks obrigatórios.

Uso: python3 evals/validar_pacote.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent

AUTORES = [
    "Schwartz", "Hopkins", "Collier", "Sugarman", "Halbert", "Makepeace",
    "Kennedy", "Whitman", "D'Souza", "Dan Henry", "Bencivenga", "Bly", "Wiebe",
    "Brunson", "Georgi", "Hormozi", "Carlton",
]

FRAMEWORKS = [
    "estágios de consciência", "sofisticação", "Life-Force 8", "admissão danosa",
    "escorregador", "sementes de curiosidade", "AIDA", "Six Essentials",
    "18 estratégias de prova", "23 elementos", "7 sacolas", "cadeia A→B→C",
    "equação de valor", "Hook", "RMBC", "bullets", "Vitória rápida",
]

PLACEHOLDERS = [r"\bTODO\b", r"\bTBD\b", r"\bFIXME\b", r"\bXXX\b", r"(?i)\blorem\b"]


def frontmatter(texto: str) -> dict:
    if not texto.startswith("---"):
        return {}
    partes = texto.split("---", 2)
    if len(partes) < 3:
        return {}
    dados = {}
    for linha in partes[1].splitlines():
        if ":" in linha and not linha.startswith(" "):
            chave, valor = linha.split(":", 1)
            dados[chave.strip()] = valor.strip()
    return dados


def main() -> int:
    erros: list[str] = []
    avisos: list[str] = []
    checks = {}

    skill = BASE / "SKILL.md"
    if not skill.exists():
        print("SKILL.md ausente")
        return 2
    texto = skill.read_text(encoding="utf-8")

    fm = frontmatter(texto)
    checks["frontmatter"] = all(k in fm for k in ("name", "description"))
    if not checks["frontmatter"]:
        erros.append("frontmatter sem name/description")
    if fm.get("name") != BASE.name:
        avisos.append(f"name='{fm.get('name')}' difere da pasta '{BASE.name}'")

    todos = list(BASE.rglob("*.md"))
    corpus = "\n".join(p.read_text(encoding="utf-8") for p in todos)

    # links internos citados no SKILL.md
    refs = re.findall(r"`((?:references|templates|examples|evals)/[^`]+)`", texto)
    faltando = [r for r in refs if not (BASE / r).exists()]
    checks["links"] = not faltando
    if faltando:
        erros.append("links quebrados: " + ", ".join(sorted(set(faltando))))

    # cobertura de autores
    ausentes = [a for a in AUTORES if a.lower() not in corpus.lower()]
    checks["autores"] = not ausentes
    if ausentes:
        erros.append("autores ausentes: " + ", ".join(ausentes))

    # frameworks obrigatórios
    sem = [f for f in FRAMEWORKS if f.lower() not in corpus.lower()]
    checks["frameworks"] = not sem
    if sem:
        erros.append("frameworks ausentes: " + ", ".join(sem))

    # placeholders
    achados = []
    for p in todos:
        t = p.read_text(encoding="utf-8")
        for ph in PLACEHOLDERS:
            if re.search(ph, t):
                achados.append(f"{p.name}:{ph}")
    checks["placeholders"] = not achados
    if achados:
        erros.append("placeholders: " + ", ".join(achados))

    # arquivos vazios
    vazios = [str(p.relative_to(BASE)) for p in todos if len(p.read_text(encoding="utf-8")) < 400]
    checks["arquivos"] = not vazios
    if vazios:
        erros.append("arquivos muito curtos: " + ", ".join(vazios))

    # selo de procedência das citações traduzidas
    traduzidas = len(re.findall(r"tradução", corpus))
    checks["procedencia"] = traduzidas >= 2
    if not checks["procedencia"]:
        avisos.append("poucas citações marcadas como tradução")

    arquivos = len(todos)
    palavras = len(re.findall(r"[\wÀ-ÿ'’-]+", corpus))
    pontos = sum(checks.values())
    total = len(checks)

    print(f"Pacote: {arquivos} arquivos .md, {palavras} palavras")
    for nome, ok in checks.items():
        print(f"  {'OK ' if ok else '-- '}{nome}")
    for a in avisos:
        print(f"  aviso: {a}")
    for e in erros:
        print(f"  ERRO: {e}")
    print(f"\nIntegridade: {pontos}/{total} — {'APROVADO' if not erros else 'REPROVADO'}")
    return 0 if not erros else 1


if __name__ == "__main__":
    raise SystemExit(main())
