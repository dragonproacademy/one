"""Roda o conjunto golden da skill (evals/cases.json) e reporta a nota. Só stdlib.

Uso: python3 evals/run_evals.py [--verbose]

Cada caso é determinístico e testa o artefato real:
  board_compile  -> scripts/board_prompt.py com overrides reais de slots + JSON do board
  doc_contains   -> o arquivo de referência contém os links/regras esperados
  script_error   -> o script falha com mensagem clara quando falta chave ou o slot é inválido
  script_output  -> o script roda sem rede (ex.: --dry-run, --list) e a saída contém o esperado
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
CASES = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))


def clean_env(tmp, unset=()):
    env = dict(os.environ)
    env["HOME"] = str(tmp)
    for name in unset:
        env.pop(name, None)
    return env


def run(cmd, tmp, unset=()):
    return subprocess.run(cmd, cwd=ROOT, env=clean_env(tmp, unset), capture_output=True, text=True, timeout=60)


def check_board(case, tmp):
    out = pathlib.Path(tmp) / f"{case['id']}.txt"
    cmd = [sys.executable, "scripts/board_prompt.py", "--out", str(out)]
    if case.get("lead_photo"):
        cmd += ["--lead-photo", "assets/exemplo-board/foto-mae.webp"]
    if case.get("labels") is False:
        cmd += ["--no-labels"]
    if case.get("negative") is False:
        cmd += ["--no-negative"]
    for key, value in case.get("slots", {}).items():
        cmd += ["--set", f"{key}={value}"]
    res = run(cmd, tmp)
    if res.returncode != 0:
        return False, f"exit {res.returncode}: {res.stderr.strip()[:200]}"
    prompt = out.read_text(encoding="utf-8")
    problems = []
    if "{{" in prompt or "}}" in prompt:
        problems.append("placeholder não substituído")
    for text in case.get("expect_contains", []):
        if text not in prompt:
            problems.append(f"falta: {text!r}")
    for text in case.get("expect_absent", []):
        if text in prompt:
            problems.append(f"não deveria conter: {text!r}")
    return (not problems), "; ".join(problems) or f"prompt com {len(prompt)} chars"


def check_doc(case, tmp):
    path = ROOT / case["file"]
    if not path.exists():
        return False, f"arquivo não existe: {case['file']}"
    text = path.read_text(encoding="utf-8")
    missing = [t for t in case["all"] if t not in text]
    return (not missing), ("falta: " + "; ".join(repr(m) for m in missing)) if missing else f"{len(case['all'])} trechos presentes"


def prepare_args(case, tmp):
    args = list(case["args"])
    if case.get("setup_jobs") is not None:
        jobs = pathlib.Path(tmp) / args[0]
        jobs.write_text(case["setup_jobs"], encoding="utf-8")
        args[0] = str(jobs)
    return args


def check_error(case, tmp):
    res = run([sys.executable, case["script"], *prepare_args(case, tmp)], tmp, case.get("env_unset", []))
    if res.returncode == 0:
        return False, "deveria falhar e saiu com 0"
    if case["expect_stderr"] not in res.stderr:
        return False, f"stderr sem {case['expect_stderr']!r}: {res.stderr.strip()[:200]}"
    return True, f"exit {res.returncode} com mensagem esperada"


def check_output(case, tmp):
    res = run([sys.executable, case["script"], *prepare_args(case, tmp)], tmp, case.get("env_unset", []))
    if res.returncode != case.get("expect_rc", 0):
        return False, f"exit {res.returncode}: {res.stderr.strip()[:200]}"
    problems = []
    for text in case.get("expect_stdout", []):
        if text not in res.stdout:
            problems.append(f"falta na saída: {text!r}")
    for text in case.get("expect_stdout_absent", []):
        if text in res.stdout:
            problems.append(f"não deveria estar na saída: {text!r}")
    return (not problems), "; ".join(problems) or "saída confere"


def main():
    verbose = "--verbose" in sys.argv
    passed, failed = 0, []
    with tempfile.TemporaryDirectory() as tmp:
        for case in CASES["cases"]:
            kind = case["kind"]
            if kind == "board_compile":
                ok, detail = check_board(case, tmp)
            elif kind == "doc_contains":
                ok, detail = check_doc(case, tmp)
            elif kind == "script_error":
                ok, detail = check_error(case, tmp)
            elif kind == "script_output":
                ok, detail = check_output(case, tmp)
            else:
                ok, detail = False, f"tipo desconhecido: {kind}"
            if ok:
                passed += 1
            else:
                failed.append(case["id"])
            if verbose or not ok:
                print(f"{'PASS' if ok else 'FAIL'} {case['id']}  {detail}")
    total = len(CASES["cases"])
    print(f"\nNota: {passed}/{total} ({passed / total * 100:.1f}%)")
    if CASES["meta"].get("total_esperado") and CASES["meta"]["total_esperado"] != total:
        print(f"AVISO: cases.json declara total_esperado={CASES['meta']['total_esperado']} mas há {total} casos")
        sys.exit(1)
    if failed:
        print("Falharam: " + ", ".join(failed))
        sys.exit(1)


if __name__ == "__main__":
    main()
