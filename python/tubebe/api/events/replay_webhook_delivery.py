# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook_delivery import WebhookDelivery
from ...types import UNSET, Response, Unset


def _get_kwargs(
    endpoint_id: str,
    event_id: str,
    *,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhook-endpoints/{endpoint_id}/deliveries/{event_id}/replay".format(
            endpoint_id=quote(str(endpoint_id), safe=""),
            event_id=quote(str(event_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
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
    idempotency_key: str | Unset = UNSET,
) -> Response[WebhookDelivery]:
    """Send a delivery again whatever its outcome (webhook debugger; sandbox)

     The webhook debugger (roadmap 10.5): queues a `succeeded` or `failed` delivery again, due at once,
    with a fresh 72-hour retry window, as it was recorded (same event `id`). Only while the debugger is
    on for your organisation (the sandbox; production answers `403 mode_disabled`, because a receiver
    that does not deduplicate on the event `id` would process a business event twice), for an enabled
    endpoint and an event within the 90-day replay window. Closed to AI agent credentials.

    Args:
        endpoint_id (str):
        event_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookDelivery]
    """

    kwargs = _get_kwargs(
        endpoint_id=endpoint_id,
        event_id=event_id,
        idempotency_key=idempotency_key,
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
    idempotency_key: str | Unset = UNSET,
) -> WebhookDelivery | None:
    """Send a delivery again whatever its outcome (webhook debugger; sandbox)

     The webhook debugger (roadmap 10.5): queues a `succeeded` or `failed` delivery again, due at once,
    with a fresh 72-hour retry window, as it was recorded (same event `id`). Only while the debugger is
    on for your organisation (the sandbox; production answers `403 mode_disabled`, because a receiver
    that does not deduplicate on the event `id` would process a business event twice), for an enabled
    endpoint and an event within the 90-day replay window. Closed to AI agent credentials.

    Args:
        endpoint_id (str):
        event_id (str):
        idempotency_key (str | Unset):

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
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    endpoint_id: str,
    event_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
) -> Response[WebhookDelivery]:
    """Send a delivery again whatever its outcome (webhook debugger; sandbox)

     The webhook debugger (roadmap 10.5): queues a `succeeded` or `failed` delivery again, due at once,
    with a fresh 72-hour retry window, as it was recorded (same event `id`). Only while the debugger is
    on for your organisation (the sandbox; production answers `403 mode_disabled`, because a receiver
    that does not deduplicate on the event `id` would process a business event twice), for an enabled
    endpoint and an event within the 90-day replay window. Closed to AI agent credentials.

    Args:
        endpoint_id (str):
        event_id (str):
        idempotency_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookDelivery]
    """

    kwargs = _get_kwargs(
        endpoint_id=endpoint_id,
        event_id=event_id,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    endpoint_id: str,
    event_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
) -> WebhookDelivery | None:
    """Send a delivery again whatever its outcome (webhook debugger; sandbox)

     The webhook debugger (roadmap 10.5): queues a `succeeded` or `failed` delivery again, due at once,
    with a fresh 72-hour retry window, as it was recorded (same event `id`). Only while the debugger is
    on for your organisation (the sandbox; production answers `403 mode_disabled`, because a receiver
    that does not deduplicate on the event `id` would process a business event twice), for an enabled
    endpoint and an event within the 90-day replay window. Closed to AI agent credentials.

    Args:
        endpoint_id (str):
        event_id (str):
        idempotency_key (str | Unset):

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
            idempotency_key=idempotency_key,
        )
    ).parsed
