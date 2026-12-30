#!/usr/bin/env bash
# Instala as 45 skills do ONE. Sem alvo explícito, não instala nada.
# Segurança: skill existente que difere da nova vai pra backup datado em
# <destino>/.one-backups/ antes de ser substituída — edição do usuário
# nunca some. O manifesto <destino>/.one-manifest.txt registra o que este
# instalador colocou; na atualização, só remove (com backup) skill que
# estava no manifesto e saiu do repo. Skill que não é do ONE não é tocada.
set -e
cd "$(dirname "$0")"

install_to() {
  dest="$1"
  mkdir -p "$dest"
  manifest="$dest/.one-manifest.txt"
  stamp="$(date +%Y%m%d%H%M%S)"
  backup() { # $1 = nome da skill em $dest
    mkdir -p "$dest/.one-backups"
    alvo="$dest/.one-backups/$1.bak-$stamp"
    n=1; while [ -e "$alvo" ]; do alvo="$dest/.one-backups/$1.bak-$stamp-$n"; n=$((n+1)); done
    mv "$dest/$1" "$alvo"
    echo "backup: $1 -> $alvo"
  }
  if [ -f "$manifest" ]; then
    while IFS= read -r nome; do
      [ -n "$nome" ] || continue
      if [ ! -d "skills/$nome" ] && [ -e "$dest/$nome" ]; then
        backup "$nome"
        echo "removida (saiu do ONE): $nome"
      fi
    done < "$manifest"
  fi
  : > "$manifest.tmp"
  for src in skills/*/; do
    nome="$(basename "$src")"
    if [ -e "$dest/$nome" ]; then
      if diff -qr "$src" "$dest/$nome" >/dev/null 2>&1; then
        echo "$nome" >> "$manifest.tmp"; continue
      fi
      backup "$nome"
    fi
    cp -R "$src" "$dest/$nome"
    echo "$nome" >> "$manifest.tmp"
  done
  mv "$manifest.tmp" "$manifest"
  echo "45 skills instaladas em $dest (backups em $dest/.one-backups, se houve)"
}

target="${1:-}"
case "$target" in
  claude) install_to "$HOME/.claude/skills";;
  codex) install_to "$HOME/.codex/skills";;
  antigravity|gemini) install_to "$HOME/.gemini/skills";;
  opencode) install_to "$HOME/.config/opencode/skills";;
  cursor)
    test -f .cursor/rules/one.mdc || { echo "Cursor: .cursor/rules/one.mdc não encontrado nesta pasta"; exit 1; }
    echo "Cursor: NADA foi instalado. A regra já está em .cursor/rules/one.mdc e as skills em skills/ na raiz deste projeto — abra esta pasta no Cursor.";;
  grok) echo "Grok/bots: NADA foi instalado. Aponte o bot pra AGENTS.md na raiz desta pasta.";;
  all)
    install_to "$HOME/.claude/skills"
    install_to "$HOME/.codex/skills"
    install_to "$HOME/.gemini/skills"
    install_to "$HOME/.config/opencode/skills"
    echo "Cursor: nada instalado (usa .cursor/rules/one.mdc) | Grok: nada instalado (usa AGENTS.md)";;
  *) echo "Uso: ./install.sh [claude|cursor|codex|antigravity|gemini|opencode|grok|all]"; exit 1;;
esac
