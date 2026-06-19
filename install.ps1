$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()
$env:PYTHONUTF8 = "1"

$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) {
    throw "Python 3.10 or newer is required."
}

& $python.Source "$PSScriptRoot\qianchuan_cli.py" doctor
if ($LASTEXITCODE -ne 0) {
    throw "Environment check failed."
}

& $python.Source "$PSScriptRoot\qianchuan_cli.py" install --force
if ($LASTEXITCODE -ne 0) {
    throw "Skill installation failed."
}

Write-Host ""
Write-Host "Installation complete. Restart Codex, then use:"
Write-Host 'Use $qianchuan-master-optimizer to run a Qianchuan diagnosis.'
