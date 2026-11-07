# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook_delivery import WebhookDelivery
from ...types import Response


def _get_kwargs(
    endpoint_id: str,
    event_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/webhook-endpoints/{endpoint_id}/deliveries/{event_id}".format(
            endpoint_id=quote(str(endpoint_id), safe=""),
            event_id=quote(str(event_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> WebhookDelivery | None:
    if response.status_code == 200:
        response_200 = WebhookDelivery.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[WebhookDelivery]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    endpoint_id: str,
    event_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[WebhookDelivery]:
    """One delivery with every attempt

     The webhook debugger (roadmap 10.5): each attempt's time, URL, request size, signing time and
    signature count, HTTP status, latency and error, and (where response capture is on: the sandbox) the
    start of the receiver's answer. The payload is the event (GET /events/{event_id}). For an AI agent
    credential the receiver's answer is removed (C3).

    Args:
        endpoint_id (str):
        event_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookDelivery]
    """

    kwargs = _get_kwargs(
        endpoint_id=endpoint_id,
        event_id=event_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    endpoint_id: str,
    event_id: str,
    *,
    client: AuthenticatedClient,
) -> WebhookDelivery | None:
    """One delivery with every attempt

     The webhook debugger (roadmap 10.5): each attempt's time, URL, request size, signing time and
    signature count, HTTP status, latency and error, and (where response capture is on: the sandbox) the
    start of the receiver's answer. The payload is the event (GET /events/{event_id}). For an AI agent
    credential the receiver's answer is removed (C3).

    Args:
        endpoint_id (str):
        event_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        WebhookDelivery
    """

    return sync_detailed(
        endpoint_id=endpoint_id,
        event_id=event_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    endpoint_id: str,
    event_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[WebhookDelivery]:
    """One delivery with every attempt

     The webhook debugger (roadmap 10.5): each attempt's time, URL, request size, signing time and
    signature count, HTTP status, latency and error, and (where response capture is on: the sandbox) the
    start of the receiver's answer. The payload is the event (GET /events/{event_id}). For an AI agent
    credential the receiver's answer is removed (C3).

    Args:
        endpoint_id (str):
        event_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookDelivery]
    """

    kwargs = _get_kwargs(
        endpoint_id=endpoint_id,
        event_id=event_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    endpoint_id: str,
    event_id: str,
    *,
    client: AuthenticatedClient,
) -> WebhookDelivery | None:
    """One delivery with every attempt

     The webhook debugger (roadmap 10.5): each attempt's time, URL, request size, signing time and
    signature count, HTTP status, latency and error, and (where response capture is on: the sandbox) the
    start of the receiver's answer. The payload is the event (GET /events/{event_id}). For an AI agent
    credential the receiver's answer is removed (C3).

    Args:
        endpoint_id (str):
        event_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        WebhookDelivery
    """

    return (
        await asyncio_detailed(
            endpoint_id=endpoint_id,
            event_id=event_id,
            client=client,
        )
    ).parsed
