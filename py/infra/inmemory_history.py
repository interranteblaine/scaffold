from collections import defaultdict, deque
from typing import Sequence
from core.history import HistoryRepo
from core.models import ChatMessage


class InMemoryHistory(HistoryRepo):
    def __init__(self, max_per_thread: int = 200):
        self._store: dict[str, deque[ChatMessage]] = defaultdict(
            lambda: deque(maxlen=max_per_thread)
        )

    def append(self, thread_id: str, msg: ChatMessage) -> None:
        self._store[thread_id].append(msg)

    def list_recent(self, thread_id: str, limit: int = 20) -> Sequence[ChatMessage]:
        d = self._store.get(thread_id, deque())
        if limit <= 0:
            return list(d)
        return list(d)[-limit:]
