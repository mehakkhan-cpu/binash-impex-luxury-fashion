$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) {
    throw "Python 3 was not found. Install Python and ensure 'python' is on PATH."
}

$previewScript = Join-Path $PSScriptRoot "preview.py"
& $python.Source $previewScript @args
exit $LASTEXITCODE
