# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook_redrive import WebhookRedrive
from ...models.webhook_redrive_result import WebhookRedriveResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    endpoint_id: str,
    *,
    body: WebhookRedrive,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhook-endpoints/{endpoint_id}/redrive".format(
            endpoint_id=quote(str(endpoint_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> WebhookRedriveResult | None:
    if response.status_code == 200:
        response_200 = WebhookRedriveResult.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[WebhookRedriveResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    endpoint_id: str,
    *,
    client: AuthenticatedClient,
    body: WebhookRedrive,
    idempotency_key: str | Unset = UNSET,
) -> Response[WebhookRedriveResult]:
    """Queue an endpoint's failed deliveries again, up to 1,000 per call (after an outage on your side)

     Redrives the endpoint's `failed` deliveries that match the filters, oldest first, whose events are
    within the 90-day replay window. Call again while `has_more` is true. The endpoint must be enabled.

    Args:
        endpoint_id (str):
        idempotency_key (str | Unset):
        body (WebhookRedrive): Which failed deliveries of the endpoint to queue again. Omitted
            filters match everything.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookRedriveResult]
    """

    kwargs = _get_kwargs(
        endpoint_id=endpoint_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    endpoint_id: str,
    *,
    client: AuthenticatedClient,
    body: WebhookRedrive,
    idempotency_key: str | Unset = UNSET,
) -> WebhookRedriveResult | None:
    """Queue an endpoint's failed deliveries again, up to 1,000 per call (after an outage on your side)

     Redrives the endpoint's `failed` deliveries that match the filters, oldest first, whose events are
    within the 90-day replay window. Call again while `has_more` is true. The endpoint must be enabled.

    Args:
        endpoint_id (str):
        idempotency_key (str | Unset):
        body (WebhookRedrive): Which failed deliveries of the endpoint to queue again. Omitted
            filters match everything.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        WebhookRedriveResult
    """

    return sync_detailed(
        endpoint_id=endpoint_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    endpoint_id: str,
    *,
    client: AuthenticatedClient,
    body: WebhookRedrive,
    idempotency_key: str | Unset = UNSET,
) -> Response[WebhookRedriveResult]:
    """Queue an endpoint's failed deliveries again, up to 1,000 per call (after an outage on your side)

     Redrives the endpoint's `failed` deliveries that match the filters, oldest first, whose events are
    within the 90-day replay window. Call again while `has_more` is true. The endpoint must be enabled.

    Args:
        endpoint_id (str):
        idempotency_key (str | Unset):
        body (WebhookRedrive): Which failed deliveries of the endpoint to queue again. Omitted
            filters match everything.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookRedriveResult]
    """

    kwargs = _get_kwargs(
        endpoint_id=endpoint_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    endpoint_id: str,
    *,
    client: AuthenticatedClient,
    body: WebhookRedrive,
    idempotency_key: str | Unset = UNSET,
) -> WebhookRedriveResult | None:
    """Queue an endpoint's failed deliveries again, up to 1,000 per call (after an outage on your side)

     Redrives the endpoint's `failed` deliveries that match the filters, oldest first, whose events are
    within the 90-day replay window. Call again while `has_more` is true. The endpoint must be enabled.

    Args:
        endpoint_id (str):
        idempotency_key (str | Unset):
        body (WebhookRedrive): Which failed deliveries of the endpoint to queue again. Omitted
            filters match everything.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        WebhookRedriveResult
    """

    return (
        await asyncio_detailed(
            endpoint_id=endpoint_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
