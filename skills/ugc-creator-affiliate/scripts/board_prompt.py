"""Monta o prompt do board de personagem a partir do JSON, com os slots preenchidos. Só stdlib.

Uso:
  python3 scripts/board_prompt.py \
    --set HAIR="long wavy chestnut-brown hair, side part" \
    --set OUTFIT_TOP="white fitted t-shirt" \
    --lead-photo foto-do-lead.jpg \
    --out projetos/cliente/prompts/board_prompt.txt \
    --out-json projetos/cliente/character_sheet.json

Opções:
  --json PATH        JSON do board (padrão: assets/character_sheet_ugc_tiktok_shop.json da skill)
  --slots FILE.json  arquivo com overrides de slots ({"HAIR": "...", ...})
  --set KEY=VALUE    override de um slot; pode repetir
  --lead-photo PATH  caminho da foto do lead: adiciona o bloco de trava de identidade (lead_photo_lock)
                     e marca o prompt para uso como image-to-image com a foto anexada
  --no-labels        gera sem textos/rótulos na imagem (labels_in_image: false)
  --no-negative      não anexa o negative_prompt ao final
  --out FILE         grava o prompt compilado (padrão: imprime na saída)
  --out-json FILE    grava o JSON preenchido (para guardar com o projeto do cliente)

Sai com erro se algum placeholder {{SLOT}} ficar sem valor.
"""
import argparse
import json
import pathlib
import re
import sys

DEFAULT_JSON = pathlib.Path(__file__).resolve().parent.parent / "assets" / "character_sheet_ugc_tiktok_shop.json"
PLACEHOLDER = re.compile(r"\{\{\s*([A-Z0-9_]+)\s*\}\}")


def compile_prompt(sheet, slots, lead_photo=None, labels=True, with_negative=True):
    prompt = sheet["character_sheet_prompt"]["prompt_compilado"]
    missing = sorted({m.group(1) for m in PLACEHOLDER.finditer(prompt) if not str(slots.get(m.group(1), "")).strip()})
    if missing:
        raise SystemExit("Slots sem valor: " + ", ".join(missing))
    prompt = PLACEHOLDER.sub(lambda m: str(slots[m.group(1)]).strip(), prompt)

    blocks = []
    lock = sheet["character_sheet_prompt"].get("lead_photo_lock")
    if lead_photo:
        if lock:
            blocks.append(lock)
        blocks.append(f"Reference image attached (identity only): {lead_photo}")
    if not labels:
        blocks.append("Do not render any text, labels, headers or letters in the image; panels only.")
    blocks.append(prompt)
    if with_negative and sheet["character_sheet_prompt"].get("negative_prompt"):
        blocks.append("Avoid: " + sheet["character_sheet_prompt"]["negative_prompt"] + ".")
    return "\n\n".join(blocks)


def main():
    p = argparse.ArgumentParser(description="Compila o prompt do board de personagem a partir do JSON")
    p.add_argument("--json", default=str(DEFAULT_JSON))
    p.add_argument("--slots")
    p.add_argument("--set", action="append", default=[], metavar="KEY=VALUE")
    p.add_argument("--lead-photo")
    p.add_argument("--no-labels", action="store_true")
    p.add_argument("--no-negative", action="store_true")
    p.add_argument("--out")
    p.add_argument("--out-json")
    a = p.parse_args()

    sheet = json.loads(pathlib.Path(a.json).read_text(encoding="utf-8"))
    slots = dict(sheet["slots"])

    if a.slots:
        overrides = json.loads(pathlib.Path(a.slots).read_text(encoding="utf-8"))
        unknown = sorted(set(overrides) - set(slots))
        if unknown:
            raise SystemExit("Slots desconhecidos em --slots: " + ", ".join(unknown))
        slots.update({k: str(v) for k, v in overrides.items()})

    for item in a.set:
        if "=" not in item:
            raise SystemExit(f"--set espera KEY=VALUE, recebeu: {item}")
        key, value = item.split("=", 1)
        key = key.strip()
        if key not in slots:
            raise SystemExit(f"Slot desconhecido: {key}. Válidos: {', '.join(slots)}")
        slots[key] = value.strip()

    if a.lead_photo and not pathlib.Path(a.lead_photo).exists():
        raise SystemExit(f"Foto do lead não encontrada: {a.lead_photo}")

    sheet["slots"] = slots
    sheet["character_sheet_prompt"]["labels_in_image"] = not a.no_labels
    if a.lead_photo:
        sheet["character_sheet_prompt"]["task"] = "image-to-image"
        sheet["character_sheet_prompt"]["reference_photo"] = a.lead_photo

    prompt = compile_prompt(sheet, slots, a.lead_photo, labels=not a.no_labels, with_negative=not a.no_negative)
    sheet["character_sheet_prompt"]["prompt_final"] = prompt

    if a.out:
        out = pathlib.Path(a.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(prompt + "\n", encoding="utf-8")
        print("Prompt salvo em", out, flush=True)
    else:
        print(prompt)
    if a.out_json:
        oj = pathlib.Path(a.out_json)
        oj.parent.mkdir(parents=True, exist_ok=True)
        oj.write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("JSON preenchido salvo em", oj, flush=True)


if __name__ == "__main__":
    main()
