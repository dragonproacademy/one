"""Gera imagem pela API Gemini (padrão: Nano Banana Pro). Só usa a biblioteca padrão do Python.

Uso (na pasta do projeto do cliente):
  python3 scripts/gen_image.py --prompt-file prompts/board_prompt.txt --ref foto-do-lead.jpg --aspect 3:2 --out board/folha.png
  python3 scripts/gen_image.py --prompt-file prompts/A01_frame.txt --ref board/selfie-falando.png --ref produto.jpg --aspect 9:16 --out frames/A01.png

Parâmetros:
  --prompt / --prompt-file   o prompt (um dos dois)
  -r, --ref                  imagem de referência; pode repetir, a ordem é a ordem das imagens citadas no prompt
  -o, --out                  arquivo de saída; com -n maior que 1 ganha sufixos _1, _2...
  -n                         quantas imagens gerar (padrão 1; geram em paralelo)
  --aspect                   proporção (padrão 9:16; board = 3:2)
  --size                     resolução 1K / 2K / 4K (padrão 2K)
  --timeout                  segundos por chamada (padrão 300)
  --retries                  tentativas extras em caso de erro (padrão 2)

Configuração (variável de ambiente ou ~/.ugc-creator-affiliate/.env):
  GEMINI_API_KEY       obrigatória
  GEMINI_BASE_URL      opcional, outro endereço compatível com a API Gemini (padrão: Google oficial)
  GEMINI_IMAGE_MODEL   opcional, padrão gemini-3-pro-image-preview (Nano Banana Pro)
"""
import argparse
import base64
import concurrent.futures
import json
import mimetypes
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import require, setting  # noqa: E402

DEFAULT_BASE = "https://generativelanguage.googleapis.com"
DEFAULT_MODEL = "gemini-3-pro-image-preview"
EXT_BY_MIME = {"image/png": ".png", "image/jpeg": ".jpg", "image/webp": ".webp"}


def build_body(prompt, refs, aspect, size):
    parts = []
    for ref in refs:
        mime = mimetypes.guess_type(ref)[0] or "image/png"
        data = base64.b64encode(pathlib.Path(ref).read_bytes()).decode()
        parts.append({"inline_data": {"mime_type": mime, "data": data}})
    parts.append({"text": prompt})
    return {
        "contents": [{"parts": parts}],
        "generationConfig": {
            "responseModalities": ["IMAGE"],
            "imageConfig": {"aspectRatio": aspect, "imageSize": size},
        },
    }


def call(body, timeout):
    key = require("GEMINI_API_KEY", "crie uma API Key no Google AI Studio")
    base = setting("GEMINI_BASE_URL", DEFAULT_BASE).rstrip("/")
    _parsed = urllib.parse.urlparse(base)
    if not ((_parsed.scheme == "https" and _parsed.netloc) or (_parsed.scheme == "http" and _parsed.hostname in ("localhost", "127.0.0.1", "::1"))):
        raise SystemExit("GEMINI_BASE_URL must use https:// (http:// only for localhost)")
    model = setting("GEMINI_IMAGE_MODEL", DEFAULT_MODEL)
    req = urllib.request.Request(
        f"{base}/v1beta/models/{model}:generateContent",
        data=json.dumps(body).encode(),
        headers={"x-goog-api-key": key, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def extract_image(result):
    texts = []
    for cand in result.get("candidates", []):
        for part in cand.get("content", {}).get("parts", []):
            inline = part.get("inlineData") or part.get("inline_data")
            if inline and inline.get("data"):
                mime = inline.get("mimeType") or inline.get("mime_type") or "image/png"
                return base64.b64decode(inline["data"]), mime
            if part.get("text"):
                texts.append(part["text"])
    reason = result.get("promptFeedback") or [c.get("finishReason") for c in result.get("candidates", [])]
    raise RuntimeError(f"O modelo não devolveu imagem. Resposta: {' '.join(texts)[:300]} | motivo: {reason}")


def generate_one(body, out_path, timeout, retries=2):
    err = ""
    for attempt in range(retries + 1):
        try:
            data, mime = extract_image(call(body, timeout))
            out = out_path.with_suffix(EXT_BY_MIME.get(mime, out_path.suffix))
            out.parent.mkdir(parents=True, exist_ok=True)
            tmp = out.with_suffix(out.suffix + ".part")
            tmp.write_bytes(data)
            tmp.replace(out)
            return out
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:300]
            if e.code in (401, 403):
                raise SystemExit(f"Falha de autenticação ({e.code}): confira GEMINI_API_KEY e se a conta tem faturamento ativo. {detail}")
            if e.code == 429:
                err = f"HTTP 429 (limite de uso): {detail}"
                time.sleep(10 * (attempt + 1))
                continue
            raise RuntimeError(f"HTTP {e.code} (sem retry: pode ter gerado e cobrado): {detail}")
        except RuntimeError:
            raise  # resposta sem imagem: repetir pode cobrar de novo
        except Exception as e:  # noqa: BLE001  (erro de rede: retry)
            err = str(e)
        if attempt < retries:
            print(f"{out_path.name}: tentativa {attempt + 1} falhou, repetindo: {err}", flush=True)
            time.sleep(5 * (attempt + 1))
    raise RuntimeError(f"{out_path.name}: não foi possível gerar: {err}")


def main():
    p = argparse.ArgumentParser(description="Gera imagem pela API Gemini (padrão Nano Banana Pro)")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--prompt")
    g.add_argument("--prompt-file")
    p.add_argument("-r", "--ref", action="append", default=[])
    p.add_argument("-o", "--out", required=True)
    p.add_argument("-n", type=int, default=1)
    p.add_argument("--aspect", default="9:16")
    p.add_argument("--size", default="2K")
    p.add_argument("--timeout", type=int, default=300)
    p.add_argument("--retries", type=int, default=2)
    a = p.parse_args()
    if not 1 <= a.n <= 8:
        raise SystemExit('-n deve ficar entre 1 e 8 (teto de custo por chamada)')
    if a.n > 1:
        print(f'Aviso de custo: {a.n} imagens pagas serao geradas (cobranca por imagem).', flush=True)

    prompt = a.prompt if a.prompt else pathlib.Path(a.prompt_file).read_text(encoding="utf-8").strip()
    for ref in a.ref:
        if not pathlib.Path(ref).exists():
            raise SystemExit(f"Imagem de referência não encontrada: {ref}")
    body = build_body(prompt, a.ref, a.aspect, a.size)

    out = pathlib.Path(a.out)
    targets = [out] if a.n == 1 else [out.with_name(f"{out.stem}_{i}{out.suffix}") for i in range(1, a.n + 1)]
    failed = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(a.n, 4)) as pool:
        futures = {pool.submit(generate_one, body, t, a.timeout, a.retries): t for t in targets}
        for f in concurrent.futures.as_completed(futures):
            try:
                print("Salvo:", f.result(), flush=True)
            except Exception as e:  # noqa: BLE001
                failed += 1
                print(e, file=sys.stderr, flush=True)
    if failed:
        raise SystemExit(f"{failed} imagem(ns) não gerada(s)")


if __name__ == "__main__":
    main()
