from infra.dynamo_connections import delete_connection
from infra.logging import get_logger

log = get_logger("ws_disconnect")


def handler(event, context):
    cid = event["requestContext"]["connectionId"]
    delete_connection(cid)
    log.info(f"disconnected: {cid}")
    return {"statusCode": 200, "body": "disconnected"}
