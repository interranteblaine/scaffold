import os
import time
from infra.dynamo_connections import put_connection
from infra.logging import get_logger

log = get_logger("ws_connect")


def handler(event, context):
    cid = event["requestContext"]["connectionId"]
    ttl_hours = int(os.environ.get("CONNECTION_TTL_HOURS", "24"))
    put_connection(cid, int(time.time()) + ttl_hours * 3600)
    log.info(f"connected: {cid}")
    return {"statusCode": 200, "body": "connected"}
