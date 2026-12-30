# Instala as 44 skills do ONE. Sem alvo explicito, nao instala nada.
# Seguranca: skill existente que difere da nova vai pra backup datado em
# <destino>\.one-backups\ antes de ser substituida. O manifesto
# <destino>\.one-manifest.txt registra o que este instalador colocou; na
# atualizacao, so remove (com backup) skill do manifesto que saiu do repo.
param([string]$Target = "")
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

function Test-SameTree($A, $B) {
  $fa = Get-ChildItem -Recurse -File $A | ForEach-Object { $_.FullName.Substring($A.Length) }
  $fb = Get-ChildItem -Recurse -File $B | ForEach-Object { $_.FullName.Substring($B.Length) }
  if ((Compare-Object $fa $fb)) { return $false }
  foreach ($rel in $fa) {
    if ((Get-FileHash "$A$rel").Hash -ne (Get-FileHash "$B$rel").Hash) { return $false }
  }
  return $true
}

function Install-To($Dest) {
  New-Item -ItemType Directory -Force -Path $Dest | Out-Null
  $Manifest = Join-Path $Dest ".one-manifest.txt"
  $Stamp = Get-Date -Format "yyyyMMddHHmmss"
  function Backup($Nome) {
    $Dir = Join-Path $Dest ".one-backups"
    New-Item -ItemType Directory -Force -Path $Dir | Out-Null
    $Alvo = Join-Path $Dir "$Nome.bak-$Stamp"
    $n = 1
    while (Test-Path $Alvo) { $Alvo = Join-Path $Dir "$Nome.bak-$Stamp-$n"; $n++ }
    Move-Item (Join-Path $Dest $Nome) $Alvo
    Write-Host "backup: $Nome -> $Alvo"
  }
  if (Test-Path $Manifest) {
    foreach ($Nome in Get-Content $Manifest) {
      if ($Nome -and -not (Test-Path "skills\$Nome") -and (Test-Path (Join-Path $Dest $Nome))) {
        Backup $Nome
        Write-Host "removida (saiu do ONE): $Nome"
      }
    }
  }
  $Novos = @()
  foreach ($Src in Get-ChildItem -Directory "skills") {
    $Nome = $Src.Name
    $Alvo = Join-Path $Dest $Nome
    if (Test-Path $Alvo) {
      if (Test-SameTree $Src.FullName $Alvo) { $Novos += $Nome; continue }
      Backup $Nome
    }
    Copy-Item -Recurse $Src.FullName $Alvo
    $Novos += $Nome
  }
  Set-Content -Path $Manifest -Value $Novos
  Write-Host "44 skills instaladas em $Dest (backups em $Dest\.one-backups, se houve)"
}

switch ($Target) {
  "claude" { Install-To "$HOME\.claude\skills" }
  "codex" { Install-To "$HOME\.codex\skills" }
  { $_ -in "antigravity", "gemini" } { Install-To "$HOME\.gemini\skills" }
  "opencode" { Install-To "$HOME\.config\opencode\skills" }
  "cursor" { Write-Host "Cursor: NADA foi instalado. A regra ja esta em .cursor\rules\one.mdc e as skills em skills\ na raiz deste projeto - abra esta pasta no Cursor." }
  "grok" { Write-Host "Grok/bots: NADA foi instalado. Aponte o bot pra AGENTS.md na raiz desta pasta." }
  "all" {
    Install-To "$HOME\.claude\skills"
    Install-To "$HOME\.codex\skills"
    Install-To "$HOME\.gemini\skills"
    Install-To "$HOME\.config\opencode\skills"
    Write-Host "Cursor: nada instalado (usa .cursor\rules\one.mdc) | Grok: nada instalado (usa AGENTS.md)"
  }
  default { Write-Host "Uso: ./install.ps1 [claude|cursor|codex|antigravity|gemini|opencode|grok|all]"; exit 1 }
}
