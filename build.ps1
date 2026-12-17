param([switch]$Offline)
$ErrorActionPreference = 'Stop'
Push-Location -LiteralPath $PSScriptRoot
try {
    $compiler = Join-Path $PSScriptRoot '.tools\tectonic.exe'
    if (-not (Test-Path -LiteralPath $compiler)) {
        $compiler = (Get-Command tectonic -CommandType Application | Select-Object -First 1).Source
    }
    New-Item -ItemType Directory -Force -Path 'output/pdf' | Out-Null
    $flags = @('--keep-logs', '--outdir', 'output/pdf')
    if ($Offline) { $flags += '-C' }
    & $compiler @flags main.tex
    if ($LASTEXITCODE -ne 0) { throw 'Tectonic build failed.' }
} finally {
    Pop-Location
}
