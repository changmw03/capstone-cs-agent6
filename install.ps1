$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not (Test-Path "$PSScriptRoot/.venv/Scripts/python.exe")) {
    if (Get-Command py -ErrorAction SilentlyContinue) { py -3 -m venv .venv }
    elseif (Get-Command python -ErrorAction SilentlyContinue) { python -m venv .venv }
    else { throw 'Install Python 3.10 or newer first.' }
    if ($LASTEXITCODE -ne 0) { throw 'Virtual environment creation failed. Install Python 3.10 or newer.' }
}
& "$PSScriptRoot/.venv/Scripts/python.exe" -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw '패키지 설치에 실패했습니다.' }
& "$PSScriptRoot/.venv/Scripts/python.exe" -c "import openai, dotenv, yaml; print('필수 패키지 확인 완료')"
