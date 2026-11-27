"""PDF tool-calling demo; fixed fixture identity is not production authentication."""
import json
from llm_client import MODEL, make_client
from order_tools import TOOLS, get_order

def main():
    client = make_client()
    session_customer = "C0017"
    messages = [
        {"role": "system", "content": "주문은 도구로 조회하세요. 조회 불가 시 다른 정보를 추측하지 마세요."},
        {"role": "user", "content": "ORD-20260901-0001 주문 상태 알려줘"},
    ]
    for _ in range(5):
        msg = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS, temperature=0).choices[0].message
        if not msg.tool_calls:
            print(msg.content)
            return
        messages.append(msg.model_dump(exclude_none=True))
        if len(msg.tool_calls) > 4:
            raise RuntimeError("도구 호출 개수 제한 초과")
        for call in msg.tool_calls:
            try:
                args = json.loads(call.function.arguments)
                if call.function.name != "get_order" or set(args) != {"order_id"} or not isinstance(args["order_id"], str):
                    raise ValueError("Invalid tool arguments")
                result = get_order(args["order_id"], session_customer)
            except (ValueError, TypeError):
                result = {"error": "INVALID_ARGUMENTS"}
            print("도구 호출:", call.function.name)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result, ensure_ascii=False)})
    print("호출 제한에 도달했습니다. 최종 답변을 생성하지 못했습니다.")

if __name__ == "__main__":
    main()
