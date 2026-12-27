param([string]$Target = "all")
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
function Install-To($Dest) {
  New-Item -ItemType Directory -Force -Path $Dest | Out-Null
  Copy-Item -Recurse -Force "skills\*" $Dest
  Write-Host "42 skills instaladas em $Dest"
}
switch ($Target) {
  "claude" { Install-To "$HOME\.claude\skills" }
  "codex" { Install-To "$HOME\.codex\skills" }
  "antigravity" { Install-To "$HOME\.gemini\skills" }
  "opencode" { Install-To "$HOME\.config\opencode\skills" }
  "cursor" { Write-Host "Cursor: regra em .cursor\rules\one.mdc e skills\ na raiz do projeto" }
  "grok" { Write-Host "Grok/bots: aponta pra AGENTS.md na raiz desta pasta" }
  "all" {
    Install-To "$HOME\.claude\skills"
    Install-To "$HOME\.codex\skills"
    Install-To "$HOME\.gemini\skills"
    Install-To "$HOME\.config\opencode\skills"
    Write-Host "Cursor usa .cursor\rules\one.mdc | Grok usa AGENTS.md"
  }
  default { Write-Host "Uso: ./install.ps1 [claude|cursor|codex|antigravity|opencode|grok|all]"; exit 1 }
}
