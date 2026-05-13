$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot

$idea = "A novelist discovers that every unpublished manuscript alters one person's memory."

Write-Host "Running auteur demo pipeline..."
aion-workflow --domain auteur --idea $idea
Write-Host "Done. See outputs under .aion_runs/."
