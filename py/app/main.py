from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Query
from fastapi.responses import PlainTextResponse
from core.chat_service import handle_message
from infra.logging import get_logger
from infra.inmemory_history import InMemoryHistory

app = FastAPI()
log = get_logger("fastapi")
history = InMemoryHistory()


@app.get("/health", response_class=PlainTextResponse)
def health() -> str:
    return "ok"


@app.websocket("/ws")
async def ws_endpoint(ws: WebSocket, thread_id: str | None = Query(default=None)):
    await ws.accept()
    # default thread = connection id; query param can override
    tid = thread_id or id(ws).__str__()
    log.info(f"client connected thread={tid}")
    try:
        while True:
            data = await ws.receive_text()
            response = handle_message(data, history=history, thread_id=tid)
            await ws.send_json(response.model_dump())
    except WebSocketDisconnect:
        log.info(f"client disconnected thread={tid}")
