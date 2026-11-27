"""School API configuration; credentials are read only from environment variables."""
import os
from openai import OpenAI

MODEL = os.environ.get("LLM_MODEL", "qwen2.5-14b-instruct")

def make_client():
    key = os.environ.get("LLM_API_KEY")
    if not key:
        raise RuntimeError("LLM_API_KEY 환경변수를 먼저 설정하세요.")
    return OpenAI(
        base_url=os.environ.get("LLM_BASE_URL", "http://localhost:8000/v1"),
        api_key=key,
        timeout=30,
        max_retries=0,
    )
