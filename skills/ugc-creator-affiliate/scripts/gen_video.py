"""Envia um lote de vídeos para o muse2api local, gera e baixa sozinho. Só usa a biblioteca padrão do Python.

Uso (na pasta do projeto do cliente):
  python3 scripts/gen_video.py jobs/lote1.json clips/ [--lang pt-BR|en] [--audio|--no-audio] [--dry-run]

Opções do usuário:
  --lang pt-BR|en   idioma da fala (padrão: pt-BR). Também aceita "language" em cada job.
  --audio           com fala e lip-sync (padrão).       Também aceita "audio": true/false em cada job.
  --no-audio        vídeo mudo, sem fala, sem voz, sem lip-sync.
  --dry-run         só imprime os prompts finais (com a trava de idioma/áudio), sem chamar o muse2api.

Formato do arquivo jobs (caminhos relativos à pasta do projeto):
  [
    {"id": "A01", "image": "frames/A01.png", "prompt_file": "prompts/A01_video.txt", "duration": 7},
    {"id": "B01", "image": "frames/B01.png", "prompt": "ou o prompt direto aqui", "duration": 5,
     "language": "en", "audio": false}
  ]
A opção passada na linha de comando vale para o lote todo e sobrescreve a do job.

Trechos que já têm <id>.mp4 na pasta de saída são pulados. Para refazer um trecho, renomeie o arquivo antigo.
A concorrência é a configurada no muse2api; este script só envia e espera o resultado.

Configuração (variável de ambiente ou ~/.ugc-creator-affiliate/.env):
  MUSE2API_KEY    obrigatória, a chave de administração do muse2api
  MUSE2API_BASE   opcional, padrão http://127.0.0.1:18610
"""
import base64
import json
import mimetypes
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import require, setting  # noqa: E402

POLL_SECONDS = 15
MAX_WAIT_SECONDS = 30 * 60
USAGE = "Uso: python3 scripts/gen_video.py <jobs.json> <pasta-de-saida> [--lang pt-BR|en] [--audio|--no-audio] [--dry-run]"
LANGUAGES = {
    "pt-br": "pt-BR", "ptbr": "pt-BR", "pt": "pt-BR", "portugues": "pt-BR", "português": "pt-BR",
    "en": "en", "english": "en", "ingles": "en", "inglês": "en",
}
AUDIO_DIRECTIVE = {
    "pt-BR": "AUDIO/DIALOGUE LOCK: Brazilian Portuguese (pt-BR). Every spoken word, in or out of quotes, is in Brazilian Portuguese with a natural Brazilian accent. Say only the words in quotes.",
    "en": "AUDIO/DIALOGUE LOCK: English (en). Every spoken word, in or out of quotes, is in English with a natural, neutral American English accent. Say only the words in quotes.",
}
SILENT_DIRECTIVE = (
    "AUDIO LOCK: NO SPEECH. Silent video: nobody talks, no lip movement, no voice-over, no dialogue, "
    "no music, no captions, no on-screen text; keep only subtle natural room ambience."
)


def normalize_language(value):
    lang = LANGUAGES.get(str(value).strip().lower())
    if not lang:
        raise SystemExit(f"Idioma inválido: {value} (use pt-BR ou en)")
    return lang


def parse_args(argv):
    opts = {"jobs": None, "out": None, "lang": None, "audio": None, "dry_run": False}
    positional = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--lang":
            if i + 1 >= len(argv):
                raise SystemExit("Falta o valor de --lang (pt-BR ou en). " + USAGE)
            opts["lang"] = normalize_language(argv[i + 1])
            i += 2
            continue
        if arg.startswith("--lang="):
            opts["lang"] = normalize_language(arg.split("=", 1)[1])
        elif arg == "--audio":
            opts["audio"] = True
        elif arg == "--no-audio":
            opts["audio"] = False
        elif arg == "--dry-run":
            opts["dry_run"] = True
        elif arg.startswith("--"):
            raise SystemExit(f"Opção desconhecida: {arg}. " + USAGE)
        else:
            positional.append(arg)
        i += 1
    if len(positional) != 2:
        raise SystemExit(USAGE)
    opts["jobs"], opts["out"] = positional
    return opts


def final_prompt(text, lang, audio):
    if not audio:
        return text + "\n\n" + SILENT_DIRECTIVE
    return text + "\n\n" + AUDIO_DIRECTIVE[lang]


def base_url():
    url = setting("MUSE2API_BASE", "http://127.0.0.1:18610").rstrip("/")
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme == "https" and parsed.netloc:
        return url
    if parsed.scheme == "http" and parsed.hostname in ("localhost", "127.0.0.1", "::1"):
        return url
    raise SystemExit("MUSE2API_BASE must use https:// (http:// only for localhost)")


def headers():
    key = require("MUSE2API_KEY", "a chave de administração definida ao instalar o muse2api")
    return {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}


def call(method, path, body=None, timeout=60):
    req = urllib.request.Request(
        base_url() + path, method=method, headers=headers(),
        data=json.dumps(body).encode() if body is not None else None,
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def data_url(path):
    mime = mimetypes.guess_type(path)[0] or "image/png"
    return f"data:{mime};base64," + base64.b64encode(pathlib.Path(path).read_bytes()).decode()


def load_prompt(job):
    if job.get("prompt_file"):
        return pathlib.Path(job["prompt_file"]).read_text(encoding="utf-8").strip()
    if job.get("prompt"):
        return job["prompt"].strip()
    raise SystemExit(f"{job.get('id')}: sem prompt nem prompt_file")


def download(url, out):
    parsed = urllib.parse.urlparse(url)
    if parsed.path.startswith("/v1/media/"):
        url = base_url() + parsed.path
        parsed = urllib.parse.urlparse(url)
    if parsed.scheme not in ("http", "https"):
        raise RuntimeError("download only accepts http:// or https:// URLs")
    base = urllib.parse.urlparse(base_url())
    dl_headers = {}
    if (parsed.scheme, parsed.netloc) == (base.scheme, base.netloc):
        dl_headers["Authorization"] = headers()["Authorization"]
    req = urllib.request.Request(url, headers=dl_headers)
    tmp = out.with_suffix(out.suffix + ".part")
    total = 0
    with urllib.request.urlopen(req, timeout=300) as resp, open(tmp, "wb") as f:
        while True:
            chunk = resp.read(1024 * 1024)
            if not chunk:
                break
            total += len(chunk)
            if total > 500 * 1024 * 1024:
                f.close(); tmp.unlink(missing_ok=True)
                raise RuntimeError("download acima do teto de 500 MB; abortado")
            f.write(chunk)
    if tmp.stat().st_size < 10_000:
        tmp.unlink()
        raise RuntimeError("arquivo baixado pequeno demais; provavelmente não é um vídeo")
    tmp.replace(out)


def main():
    opts = parse_args(sys.argv[1:])
    jobs = json.loads(pathlib.Path(opts["jobs"]).read_text(encoding="utf-8"))
    out_dir = pathlib.Path(opts["out"])
    if not opts["dry_run"]:
        out_dir.mkdir(parents=True, exist_ok=True)

    pending = {}
    for job in jobs:
        lang = opts["lang"] or normalize_language(job.get("language", "pt-BR"))
        audio = opts["audio"] if opts["audio"] is not None else job.get("audio", True)
        if not isinstance(audio, bool):
            raise SystemExit(f"{job.get('id')}: audio deve ser true ou false")
        prompt = final_prompt(load_prompt(job), lang, audio)
        if opts["dry_run"]:
            print(json.dumps({"id": job.get("id"), "language": lang, "audio": audio, "prompt": prompt}, ensure_ascii=False), flush=True)
            continue
        if not re.fullmatch(r"[A-Za-z0-9_-]+", str(job.get("id", ""))):
            raise SystemExit(f"id de job invalido: {job.get('id')!r} (use letras, numeros, - e _)")
        out = (out_dir / f"{job['id']}.mp4").resolve()
        if out.parent != out_dir.resolve():
            raise SystemExit(f"id de job fora da pasta de saida: {job['id']!r}")
        if out.exists():
            print(job["id"], "já existe, pulando", flush=True)
            continue
        body = {"prompt": prompt, "duration": int(job.get("duration", 8)), "aspect_ratio": "9:16"}
        if job.get("image"):
            if not pathlib.Path(job["image"]).exists():
                raise SystemExit(f"{job['id']}: frame inicial não encontrado: {job['image']}")
            body["image"] = data_url(job["image"])
        try:
            task = call("POST", "/v1/videos", body)
        except urllib.error.HTTPError as e:
            print(job["id"], f"falha ao enviar HTTP {e.code}: {e.read().decode(errors='replace')[:300]}", flush=True)
            continue
        except urllib.error.URLError as e:
            raise SystemExit(f"Não conectou ao muse2api ({base_url()}): {e.reason}. Confira se o Docker e o muse2api estão rodando.")
        pending[task["id"]] = (job["id"], out, time.time())
        print(job["id"], "enviado", task["id"], flush=True)

    failed = []
    while pending:
        time.sleep(POLL_SECONDS)
        for tid, (jid, out, started) in list(pending.items()):
            try:
                task = call("GET", f"/v1/videos/{tid}")
            except Exception as e:  # noqa: BLE001
                print(jid, "erro ao consultar, tenta de novo depois:", e, flush=True)
                continue
            status = task.get("status")
            if status in ("completed", "succeeded", "success", "done"):
                try:
                    download(task["result"]["url"], out)
                    print(jid, "pronto", out, flush=True)
                except Exception as e:  # noqa: BLE001
                    print(jid, "falha no download:", e, flush=True)
                    failed.append(jid)
                del pending[tid]
            elif status in ("failed", "error", "cancelled"):
                print(jid, "falhou:", str(task.get("error") or "")[:300], flush=True)
                failed.append(jid)
                del pending[tid]
            elif time.time() - started > MAX_WAIT_SECONDS:
                print(jid, "passou de 30 minutos, desistindo; id da tarefa:", tid, flush=True)
                failed.append(jid)
                del pending[tid]
    if failed:
        raise SystemExit("Trechos não concluídos: " + ", ".join(failed))


if __name__ == "__main__":
    main()
