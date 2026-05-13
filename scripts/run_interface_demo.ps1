$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location $repoRoot

$idea = "Design a workspace dashboard for independent UI designers to track projects, tasks, and feedback."

Write-Host "Running interface demo pipeline..."
aion-workflow --domain interface --idea $idea
Write-Host "Done. See outputs under .aion_runs/."
