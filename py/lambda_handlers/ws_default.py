import json
from core.chat_service import handle_message
from infra.ws_management import post_to_connection
from infra.logging import get_logger
from infra.dynamo_history import DynamoHistory

log = get_logger("ws_default")
_history = DynamoHistory()


def handler(event, context):
    cid = event["requestContext"]["connectionId"]
    body = event.get("body") or "{}"

    # client may send {"thread_id":"..."}; fall back to connectionId
    try:
        parsed = json.loads(body)
    except Exception:
        parsed = {}
    thread_id = parsed.get("thread_id") or cid

    resp = (
        handle_message(parsed, history=_history, thread_id=thread_id)
        .model_dump_json()
        .encode("utf-8")
    )
    post_to_connection(event, cid, resp)
    log.info(f"replied to {cid} thread={thread_id}")
    return {"statusCode": 200, "body": "ok"}
