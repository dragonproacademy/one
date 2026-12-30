"""Puxa os pacotes de skills do site https://agent.enrichlabs.ai/skills para a pasta do projeto. Só stdlib.

Cada pacote é baixado em zip de https://agent.enrichlabs.ai/skills/download?pack=<slug>
e extraído em <out>/<pacote>/<skill>/SKILL.md, com um INDEX.md no fim.

Uso (na raiz do projeto):
  python3 scripts/fetch_enrichlabs_skills.py                # todos os pacotes -> skills/enrichlabs
  python3 scripts/fetch_enrichlabs_skills.py --pack ugc
  python3 scripts/fetch_enrichlabs_skills.py --pack ugc,meta-ads --out skills/enrichlabs
  python3 scripts/fetch_enrichlabs_skills.py --list
"""
import argparse
import hashlib
import io
import shutil
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile

SITE = "https://agent.enrichlabs.ai/skills"
DOWNLOAD = "https://agent.enrichlabs.ai/skills/download?pack="
PACKS = {
    "meta-ads": ("Meta Ads", 30),
    "ugc": ("UGC", 24),
    "short-video": ("TikTok + Reels", 30),
    "launch": ("Launch", 22),
    "x": ("X", 26),
    "email": ("Email", 24),
}


ALLOWED_HOST = "agent.enrichlabs.ai"
MAX_DOWNLOAD_BYTES = 100 * 1024 * 1024


def fetch(url):
    # Lista de dominios travada: so https no host oficial. A fonte nao
    # publica checksum, entao nao inventamos hash: o SHA-256 do pacote e
    # impresso pra registro e o conteudo cai em quarentena (ver main).
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.hostname != ALLOWED_HOST:
        raise SystemExit(f"URL fora da lista permitida (https://{ALLOWED_HOST}): {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    chunks, total = [], 0
    with urllib.request.urlopen(req, timeout=60) as resp:
        while True:
            chunk = resp.read(1024 * 1024)
            if not chunk:
                break
            total += len(chunk)
            if total > MAX_DOWNLOAD_BYTES:
                raise SystemExit("download acima do teto de 100 MB; abortado")
            chunks.append(chunk)
    return b"".join(chunks)


MAX_FILE_BYTES = 10 * 1024 * 1024
MAX_TOTAL_BYTES = 100 * 1024 * 1024


def safe_extract(data, dest):
    count = 0
    total = 0
    dest_resolved = pathlib.Path(dest).resolve()
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        for info in zf.infolist():
            if info.is_dir():
                continue
            normalized = info.filename.replace("\\", "/")
            parts = pathlib.PurePosixPath(normalized).parts
            if normalized.startswith("/") or ".." in parts or not parts:
                print("ignorado (caminho suspeito):", info.filename, flush=True)
                continue
            if info.file_size > MAX_FILE_BYTES or total + info.file_size > MAX_TOTAL_BYTES:
                print("ignorado (tamanho acima do limite):", info.filename, flush=True)
                continue
            target = dest_resolved.joinpath(*parts).resolve()
            if not target.is_relative_to(dest_resolved):
                print("ignorado (caminho suspeito):", info.filename, flush=True)
                continue
            payload = zf.read(info)
            if len(payload) > MAX_FILE_BYTES or total + len(payload) > MAX_TOTAL_BYTES:
                print("ignorado (tamanho acima do limite):", info.filename, flush=True)
                continue
            total += len(payload)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
            if normalized.endswith("SKILL.md"):
                count += 1
    return count


def description_of(skill_md):
    lines = skill_md.read_text(encoding="utf-8", errors="replace").splitlines()
    for line in lines:
        if line.startswith("description:"):
            return line.split(":", 1)[1].strip().strip('"').strip("'")
    return ""


def write_index(out):
    rows = []
    for pack, (title, _) in PACKS.items():
        pack_dir = out / pack
        if not pack_dir.is_dir():
            continue
        for skill_dir in sorted(p for p in pack_dir.iterdir() if p.is_dir()):
            md = skill_dir / "SKILL.md"
            if md.exists():
                rel = "skills/enrichlabs/" + f"{pack}/{skill_dir.name}/SKILL.md"
                rows.append((title, pack, skill_dir.name, description_of(md), rel))
    lines = [
        "# Skills de referência — Winning Skills (EnrichLabs)",
        "",
        f"Fonte: {SITE} (pacotes baixados de {DOWNLOAD}<pacote>).",
        "Atualizar com: `python3 scripts/fetch_enrichlabs_skills.py`.",
        "",
        f"Total: {len(rows)} skills.",
        "",
        "| Pacote | Skill | O que faz | Arquivo |",
        "|---|---|---|---|",
    ]
    for title, pack, name, desc, rel in rows:
        lines.append(f"| {title} | `{name}` | {desc.replace('|', '/')} | `{rel}` |")
    (out / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description="Puxa as skills de referência do site da EnrichLabs.")
    parser.add_argument("--pack", default="all", help="pacotes separados por vírgula (padrão: all)")
    parser.add_argument("--out", default=str(pathlib.Path.cwd() / "skills" / "enrichlabs"), help="pasta de saída")
    parser.add_argument("--list", action="store_true", help="lista os pacotes e sai")
    parser.add_argument("--aceito-terceiros", action="store_true",
                        help="ativa o conteudo de terceiro apos revisao (sem isso, fica em quarentena)")
    args = parser.parse_args()

    if args.list:
        for slug, (title, count) in PACKS.items():
            print(f"{slug:12} {title:16} {count} skills")
        return

    slugs = list(PACKS) if args.pack == "all" else [p.strip() for p in args.pack.split(",") if p.strip()]
    unknown = [s for s in slugs if s not in PACKS]
    if unknown:
        raise SystemExit(f"Pacote desconhecido: {', '.join(unknown)} (use: {', '.join(PACKS)} ou all)")

    out = pathlib.Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    total = 0
    for slug in slugs:
        try:
            data = fetch(DOWNLOAD + slug)
        except urllib.error.URLError as e:
            raise SystemExit(f"Falha ao baixar o pacote {slug}: {e}")
        digest = hashlib.sha256(data).hexdigest()
        quarentena = out / ".quarentena" / slug
        if quarentena.exists():
            shutil.rmtree(quarentena)
        count = safe_extract(data, quarentena)
        total += count
        print(f"{slug}: {count} skills em quarentena | sha256 do pacote: {digest}", flush=True)
        if args.aceito_terceiros:
            destino = out / slug
            if destino.exists():
                shutil.rmtree(destino)
            shutil.move(str(quarentena), str(destino))
            print(f"{slug}: ativado em {destino} (conteudo de terceiro, revisao e sua)", flush=True)
    if not args.aceito_terceiros:
        print("AVISO: conteudo de terceiro NAO auditado pelo ONE, sem checksum da fonte.")
        print(f"Revise os SKILL.md em {out / '.quarentena'} e, se aprovar, rode de novo com --aceito-terceiros.")
        print(f"Total: {total} em quarentena, nada ativado")
        return
    indexed = write_index(out)
    print(f"Total: {total} baixadas, {indexed} no INDEX.md em {out}")


if __name__ == "__main__":
    main()
