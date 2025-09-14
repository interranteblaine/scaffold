from abc import ABC, abstractmethod
from typing import Sequence
from .models import ChatMessage


class HistoryRepo(ABC):
    @abstractmethod
    def append(self, thread_id: str, msg: ChatMessage) -> None: ...
    @abstractmethod
    def list_recent(self, thread_id: str, limit: int = 20) -> Sequence[ChatMessage]: ...
