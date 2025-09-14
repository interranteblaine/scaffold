import os
from typing import TYPE_CHECKING, Sequence, List
import boto3
from core.history import HistoryRepo
from core.models import ChatMessage

if TYPE_CHECKING:
    from mypy_boto3_dynamodb.service_resource import Table
    from mypy_boto3_dynamodb import DynamoDBServiceResource

_TABLE = os.environ.get("CHAT_TABLE", "chat_messages")
_dynamo: DynamoDBServiceResource = boto3.resource("dynamodb")
_table: Table = _dynamo.Table(_TABLE)


def _pk(thread_id: str) -> str:
    return f"thread#{thread_id}"


class DynamoHistory(HistoryRepo):
    def append(self, thread_id: str, msg: ChatMessage) -> None:
        item = {
            "pk": _pk(thread_id),
            "sk": msg.ts,  # ISO string sorts by time
            "role": msg.role,
            "content": msg.content,
        }
        _table.put_item(Item=item)

    def list_recent(self, thread_id: str, limit: int = 20) -> Sequence[ChatMessage]:
        resp = _table.query(
            KeyConditionExpression="pk = :p",
            ExpressionAttributeValues={":p": _pk(thread_id)},
            ScanIndexForward=False,  # newest first
            Limit=max(1, limit),
        )
        items: List[ChatMessage] = []
        for it in resp.get("Items", []):
            items.append(ChatMessage(role=it["role"], content=it["content"], ts=it["sk"]))
        return list(reversed(items))  # return oldest→newest
