"""Run a real connection test; print only measured usage and elapsed time."""
import time
from llm_client import MODEL, make_client

def main():
    client = make_client()
    models = {model.id for model in client.models.list().data}
    if MODEL not in models:
        raise RuntimeError("설정된 모델이 서버 목록에 없습니다. LLM_MODEL을 확인하세요.")
    start = time.perf_counter()
    result = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": "안녕하세요. 연결 확인 중입니다. 짧게 답해주세요."}],
        temperature=0,
    )
    print(result.choices[0].message.content)
    print(f"실측 응답 시간: {time.perf_counter() - start:.2f}초")
    if result.usage:
        print(f"입력 토큰: {result.usage.prompt_tokens}, 출력 토큰: {result.usage.completion_tokens}")
    else:
        print("토큰 사용량: 서버에서 미제공")

if __name__ == "__main__":
    main()
