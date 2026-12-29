#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
target="${1:-all}"
install_to(){ mkdir -p "$1"; cp -R skills/. "$1"/; echo "43 skills instaladas em $1"; }
case "$target" in
  claude) install_to "$HOME/.claude/skills";;
  codex) install_to "$HOME/.codex/skills";;
  antigravity|gemini) install_to "$HOME/.gemini/skills";;
  opencode) install_to "$HOME/.config/opencode/skills";;
  cursor) test -f .cursor/rules/one.mdc || { echo "Cursor: .cursor/rules/one.mdc não encontrado nesta pasta"; exit 1; }; echo "Cursor: regra já em .cursor/rules/one.mdc e skills/ na raiz do projeto";;
  grok) echo "Grok/bots: aponta pra AGENTS.md na raiz desta pasta";;
  all)
    install_to "$HOME/.claude/skills"
    install_to "$HOME/.codex/skills"
    install_to "$HOME/.gemini/skills"
    install_to "$HOME/.config/opencode/skills"
    echo "Cursor usa .cursor/rules/one.mdc | Grok usa AGENTS.md";;
  *) echo "Uso: ./install.sh [claude|cursor|codex|antigravity|opencode|grok|all]"; exit 1;;
esac
