from pydantic import BaseModel, Field
from datetime import datetime, timezone


class ClientMessage(BaseModel):
    name: str | None = Field(default=None, description="Who to greet")
    thread_id: str | None = None  # optional; defaults later


class ServerMessage(BaseModel):
    type: str = "hello"
    message: str
    thread_id: str | None = None  # echo back which thread


class ChatMessage(BaseModel):
    role: str  # "user" | "assistant"
    content: str
    ts: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
