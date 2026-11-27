$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$pythonExe = Join-Path $PSScriptRoot '.venv/Scripts/python.exe'
$temporaryKey = -not $env:LLM_API_KEY
try {
    Write-Host '=== Install required packages ===' -ForegroundColor Cyan
    & "$PSScriptRoot/install.ps1"
    if (-not $env:LLM_BASE_URL) { $env:LLM_BASE_URL = 'http://localhost:8000/v1' }
    if (-not $env:LLM_MODEL) { $env:LLM_MODEL = 'qwen2.5-14b-instruct' }
    if ($temporaryKey) {
        $secret = Read-Host 'School API key (hidden input; not saved)' -AsSecureString
        $env:LLM_API_KEY = [System.Net.NetworkCredential]::new('', $secret).Password
    }
    $results = @()
    foreach ($exampleFile in @('01_chat.py','02_tool_calling.py','03_naive_rag.py')) {
        Write-Host "`n=== $exampleFile ===" -ForegroundColor Cyan
        & $pythonExe $exampleFile
        $results += [pscustomobject]@{Example=$exampleFile; ExitCode=$LASTEXITCODE}
    }
    Write-Host "`n=== Results (ExitCode 0 means completed) ==="
    $results | Format-Table -AutoSize
} catch {
    Write-Host $_.Exception.Message -ForegroundColor Red
} finally {
    if ($temporaryKey) { Remove-Item Env:LLM_API_KEY -ErrorAction SilentlyContinue }
    Read-Host 'Press Enter to close'
}
