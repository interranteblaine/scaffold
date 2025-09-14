from __future__ import annotations
from typing import TYPE_CHECKING
import boto3

if TYPE_CHECKING:
    from mypy_boto3_apigatewaymanagementapi import ApiGatewayManagementApiClient


def _client_from_event(event) -> ApiGatewayManagementApiClient:
    # Build endpoint from event.requestContext (avoid env drift)
    ctx = event["requestContext"]
    endpoint = f"https://{ctx['domainName']}/{ctx['stage']}"
    return boto3.client("apigatewaymanagementapi", endpoint_url=endpoint)


def post_to_connection(event, connection_id: str, data: bytes) -> None:
    client = _client_from_event(event)
    client.post_to_connection(ConnectionId=connection_id, Data=data)
