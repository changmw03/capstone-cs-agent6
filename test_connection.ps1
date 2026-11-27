param([ValidateSet('01_chat.py', '02_tool_calling.py', '03_naive_rag.py')][string]$Example = '01_chat.py')
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not $env:LLM_BASE_URL) { $env:LLM_BASE_URL = 'http://localhost:8000/v1' }
if (-not $env:LLM_MODEL) { $env:LLM_MODEL = 'qwen2.5-14b-instruct' }
$temporaryKey = -not $env:LLM_API_KEY
try {
    if ($temporaryKey) {
        $secret = Read-Host '학교 API 키 (화면에 표시되지 않음)' -AsSecureString
        $env:LLM_API_KEY = [System.Net.NetworkCredential]::new('', $secret).Password
    }
    & "$PSScriptRoot/.venv/Scripts/python.exe" $Example
    if ($LASTEXITCODE -ne 0) { throw '연결 테스트에 실패했습니다.' }
} finally {
    if ($temporaryKey) { Remove-Item Env:LLM_API_KEY -ErrorAction SilentlyContinue }
}
