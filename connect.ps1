$ErrorActionPreference = 'Stop'
if (Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue) {
    Write-Host '8000번 포트가 이미 사용 중입니다. 기존 프로세스를 그대로 둡니다. 학교 터널인지 확인하세요.'
    exit
}
Write-Host '학교 안내 PDF의 SSH 비밀번호를 입력하세요. 이 창은 연결 중 계속 열어두세요.'
ssh -N -o ExitOnForwardFailure=yes -o ServerAliveInterval=30 -L 127.0.0.1:8000:localhost:8000 tunnel@117.16.244.167
