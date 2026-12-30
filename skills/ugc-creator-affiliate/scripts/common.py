"""Configuração compartilhada pelos scripts. Só usa a biblioteca padrão do Python.

Ordem de leitura: variável de ambiente primeiro; se não existir, ~/.ugc-creator-affiliate/.env.
As chaves ficam só na memória: nunca são impressas nem gravadas em arquivo.
"""
import os
import pathlib
import stat

ENV_FILE = pathlib.Path.home() / ".ugc-creator-affiliate" / ".env"


def _load_env_file():
    values = {}
    if ENV_FILE.exists():
        if os.name == "posix" and stat.S_IMODE(ENV_FILE.stat().st_mode) & 0o077:
            raise SystemExit(
                f"{ENV_FILE} esta legivel por outros usuarios. "
                f"Rode: chmod 600 {ENV_FILE} (chave nunca em arquivo aberto)"
            )
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip().strip('"').strip("'")
    return values


_FILE_VALUES = _load_env_file()


def setting(name, default=""):
    """Retorna um item de configuração: ambiente > arquivo > padrão. Vazio conta como não preenchido."""
    value = os.environ.get(name) or _FILE_VALUES.get(name) or ""
    return value or default


def require(name, hint):
    value = setting(name)
    if not value:
        raise SystemExit(f"Falta {name}: {hint} (coloque em {ENV_FILE} ou defina como variável de ambiente)")
    return value
