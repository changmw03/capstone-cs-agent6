"""Read-only order tool with session ownership enforcement."""
import json
from pathlib import Path

def get_order(order_id, customer_id):
    orders = json.loads((Path(__file__).parent / "data/system/orders.json").read_text(encoding="utf-8"))
    order = next((o for o in orders if o["order_id"] == order_id), None)
    if order is None or order["customer_id"] != customer_id:
        return {"error": "NOT_ACCESSIBLE", "message": "본인 주문만 조회 가능합니다."}
    return {key: order[key] for key in ("order_id", "status", "items")}

TOOLS = [{"type": "function", "function": {
    "name": "get_order", "description": "본인 주문 상태 조회",
    "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}},
                   "required": ["order_id"], "additionalProperties": False}
}}]
