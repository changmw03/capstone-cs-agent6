"""Educational baseline only: no approval/date filter, no business execution."""
from llm_client import MODEL, make_client
from policy_search import search

def main():
    print("환경설정 PDF의 비교용 Naive RAG 예제입니다. 실제 고객 안내용이 아닙니다.")
    question = "무료 배송 기준이 얼마인가요?"
    docs = search(question)
    for doc in docs:
        print(doc["meta"]["doc_id"], doc["meta"]["status"], doc["meta"]["title"])
    context = "\n\n".join(d["text"] for d in docs)
    result = make_client().chat.completions.create(
        model=MODEL, temperature=0,
        messages=[{"role": "user", "content": f"다음 문서를 참고하여 질문에 답변하세요.\n참고 문서:\n{context}\n질문: {question}"}],
    )
    print(result.choices[0].message.content)

if __name__ == "__main__":
    main()
