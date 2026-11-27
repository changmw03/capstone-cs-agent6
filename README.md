# Capstone CS Agent

이커머스 고객 상담 캡스톤의 시작 코드와 학교 제공 가상 데이터입니다. 완성된 상담 앱이 아니라 환경설정 PDF의 기본 호출, Tool Calling, Naive RAG 실습을 실행한 단계입니다.

## 브랜치

- main: 공통 시작 코드 및 통합
- team1, team2, team3, team4: 팀원별 작업 공간 (역할 미정)

각 브랜치는 동일한 시작 코드를 갖습니다. 담당 브랜치에서 작업하고 main으로 Pull Request를 만들어 통합하세요. 브랜치는 접근 권한을 나누는 기능이 아닙니다. 저장소 소유자가 팀원을 Collaborator로 초대해야 업로드할 수 있습니다.

## Windows 실행

1. Python 3.10 이상을 설치합니다.
2. 저장소를 내려받고 학교 안내에 따라 SSH 터널을 연결합니다. 이미 연결된 터널은 그대로 둡니다.
3. Run-All.cmd를 실행합니다. 가상환경이 없으면 만들고 필수 패키지를 설치합니다.
4. 학교 API 키를 숨김 입력하면 세 예제가 순서대로 실행됩니다. 키는 파일에 저장되지 않습니다.

개별 실행은 PowerShell에서 아래처럼 합니다.

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
powershell -ExecutionPolicy Bypass -File .\test_connection.ps1 -Example 01_chat.py
powershell -ExecutionPolicy Bypass -File .\test_connection.ps1 -Example 02_tool_calling.py
powershell -ExecutionPolicy Bypass -File .\test_connection.ps1 -Example 03_naive_rag.py
```

환경변수: LLM_API_KEY (필수), LLM_BASE_URL (기본 http://localhost:8000/v1), LLM_MODEL (기본 qwen2.5-14b-instruct).
학교 터널 비밀번호와 API 키는 팀원 각자가 학교 안내로 확인합니다. 커밋하지 마세요.

## 파일

- llm_client.py: 환경변수 기반 LLM 연결
- 01_chat.py: 실제 답변 생성 및 시간·토큰 측정
- order_tools.py / 02_tool_calling.py: 주문 소유권 검사와 도구 호출 예제
- policy_search.py / 03_naive_rag.py: 비교용 기본 정책 검색
- data/system: 고객 50, 상품 100, 주문 200, 배송 200, 쿠폰 50, 상품별 반품 조건 100
- data/knowledge: 정책 55개를 담은 Markdown 5개, FAQ 100개, 상담 이력 200개
- data/eval_public.jsonl: 공개 평가 30건 (검색 근거로 넣지 말 것)

## 확인된 실행과 한계

2026-11-27 사용자 PC 실행 화면에서 세 예제 ExitCode 0을 확인했습니다. 이는 실습 실행 확인이며 전체 평가 정확도나 성능 평가가 아닙니다.

02는 고정 가상 고객 C0017을 사용하는 데모입니다. 실제 인증 기능은 아직 없습니다.
03은 승인·기간 필터가 없는 Naive RAG입니다. 미승인 정책과 악성 문서가 데이터에 포함되므로 고객용으로 사용하면 안 됩니다. 정책 필터, Workflow, 보안 강화, 전체 평가, UI는 향후 구현 대상입니다.

가상환경, API 키, 개인 설정, PDF 및 인증 정보 HTML은 저장소에 포함하지 않습니다. 선택 패키지는 필요에 따라 추가합니다.
