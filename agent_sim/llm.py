"""로컬 Ollama(LLM) 호출 헬퍼."""
import json
import ollama

from .config import OLLAMA_HOST, LLM_MODEL

_client = ollama.Client(host=OLLAMA_HOST)


def check_ollama():
    try:
        _client.list()
        return True, "ok"
    except Exception as e:
        return False, str(e)


def chat(system, user):
    """일반 텍스트 응답"""
    resp = _client.chat(model=LLM_MODEL, messages=[
        {"role": "system", "content": system},
        {"role": "user", "content": user},
    ])
    return resp.message.content.strip()


def chat_json(system, user, default=None):
    """JSON 응답 (format=json 강제). 실패하면 default 반환."""
    try:
        resp = _client.chat(model=LLM_MODEL, messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ], format="json")
        return json.loads(resp.message.content)
    except Exception:
        return default if default is not None else {}
