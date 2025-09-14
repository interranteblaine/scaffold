import os
from typing import TYPE_CHECKING, Optional
import boto3

if TYPE_CHECKING:
    from mypy_boto3_dynamodb.service_resource import Table
    from mypy_boto3_dynamodb import DynamoDBServiceResource

_TABLE = os.environ.get("CONNECTIONS_TABLE", "ws_connections")
_dynamo: DynamoDBServiceResource = boto3.resource("dynamodb")
_table: Table = _dynamo.Table(_TABLE)


def put_connection(connection_id: str, ttl_epoch: Optional[int] = None) -> None:
    item = {"pk": connection_id}
    if ttl_epoch:
        item["ttl"] = ttl_epoch
    _table.put_item(Item=item)


def delete_connection(connection_id: str) -> None:
    _table.delete_item(Key={"pk": connection_id})
