from .models import ClientMessage, ServerMessage, ChatMessage
from .history import HistoryRepo


def handle_message(raw: dict | str, *, history: HistoryRepo, thread_id: str) -> ServerMessage:
    import json

    if isinstance(raw, str):
        try:
            raw = json.loads(raw)
        except Exception:
            raw = {}
    msg = ClientMessage(**raw)
    who = msg.name or "world"

    # 1) save user message (optional content is just the name for hello world)
    history.append(thread_id, ChatMessage(role="user", content=msg.model_dump_json()))

    # 2) produce response (hello world)
    reply = ServerMessage(message=f"Hello, {who}!", thread_id=thread_id)

    # 3) save assistant message
    history.append(thread_id, ChatMessage(role="assistant", content=reply.model_dump_json()))

    return reply
