#!/usr/bin/env python3
"""Valida o repo ONE: frontmatter YAML das skills, name=pasta, contagem
nos arquivos de vitrine, links locais, trio AGENTS/CLAUDE/GEMINI igual e
referências AdSkills idênticas entre cópias. Só stdlib + PyYAML se houver;
sem PyYAML, usa um parser mínimo que pega o erro clássico (description
sem aspas com ': ' no meio). Sai 1 se algo falhar."""
import hashlib
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
erros = []


def frontmatter(texto):
    if not texto.startswith("---\n"):
        return None
    fim = texto.find("\n---", 4)
    return texto[4:fim] if fim > 0 else None


def parse_yaml(bloco):
    try:
        import yaml
        return yaml.safe_load(bloco)
    except ImportError:
        dados = {}
        for linha in bloco.splitlines():
            if not linha or linha[0] in " \t-#":
                continue
            m = re.match(r"^([\w-]+):\s?(.*)$", linha)
            if not m:
                raise ValueError(f"linha YAML inválida: {linha!r}")
            valor = m.group(2)
            if valor and valor[0] not in "\"'>|[{" and ": " in valor:
                raise ValueError(f"valor sem aspas com ': ' quebra o YAML: {linha[:60]!r}")
            dados[m.group(1)] = valor.strip("\"'")
        return dados


skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
for pasta in skills:
    md = pasta / "SKILL.md"
    if not md.exists():
        erros.append(f"{pasta.name}: sem SKILL.md")
        continue
    bloco = frontmatter(md.read_text(encoding="utf-8"))
    if bloco is None:
        erros.append(f"{pasta.name}: sem frontmatter")
        continue
    try:
        dados = parse_yaml(bloco) or {}
    except Exception as e:  # noqa: BLE001
        erros.append(f"{pasta.name}: YAML inválido: {e}")
        continue
    if dados.get("name") != pasta.name:
        erros.append(f"{pasta.name}: name={dados.get('name')!r} != pasta")
    if not dados.get("description"):
        erros.append(f"{pasta.name}: sem description")

total = len(skills)
for arq in ["README.md", "VITRINE.md", "index.html", "AGENTS.md", ".cursor/rules/one.mdc"]:
    texto = (ROOT / arq).read_text(encoding="utf-8")
    if f"{total} skills" not in texto and f"{total} Funcion" not in texto:
        erros.append(f"{arq}: não declara {total} skills")
    if arq != "index.html":  # index tem linha do tempo histórica (41) e subconjunto (12)
        for n in re.findall(r"\b(\d{2}) skills\b", texto):
            if int(n) != total:
                erros.append(f"{arq}: diz {n} skills, repo tem {total}")

# links locais em markdown/HTML da raiz e das SKILL.md
for arq in [ROOT / "README.md", ROOT / "VITRINE.md", ROOT / "index.html",
            *sorted((ROOT / "skills").glob("*/SKILL.md"))]:
    texto = arq.read_text(encoding="utf-8", errors="replace")
    for alvo in re.findall(r"\]\(([^)\s]+)\)|(?:src|href)=\"([^\"]+)\"", texto):
        link = alvo[0] or alvo[1]
        if re.match(r"^(https?://|mailto:|#|data:)", link):
            continue
        destino = (arq.parent / link.split("#")[0]).resolve()
        if link.split("#")[0] and not destino.exists():
            erros.append(f"{arq.relative_to(ROOT)}: link quebrado {link}")

# trio de instruções idêntico (fonte única documentada em MANUTENCAO.md)
hashes = {hashlib.md5((ROOT / n).read_bytes()).hexdigest()
          for n in ["AGENTS.md", "CLAUDE.md", "GEMINI.md"]}
if len(hashes) != 1:
    erros.append("AGENTS.md/CLAUDE.md/GEMINI.md divergiram (ver MANUTENCAO.md)")

# referências AdSkills copiadas: todas as cópias iguais
for nome in ["adskills-output-voice.md", "connected-account-safety.md"]:
    copias = sorted((ROOT / "skills").glob(f"*/references/{nome}"))
    hs = {hashlib.md5(c.read_bytes()).hexdigest() for c in copias}
    if len(hs) > 1:
        erros.append(f"references/{nome}: {len(copias)} cópias divergiram (ver MANUTENCAO.md)")

if erros:
    print(f"FALHOU ({len(erros)}):")
    for e in erros:
        print(" -", e)
    sys.exit(1)
print(f"OK: {total} skills, frontmatter válido, name=pasta, contagem, links, trio e referências conferem")
