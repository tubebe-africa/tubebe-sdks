# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stock_movement_batch import StockMovementBatch
from ...models.stock_movement_batch_result import StockMovementBatchResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: StockMovementBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_connection, Unset):
        headers["Tubebe-Connection"] = tubebe_connection

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/inventory/movement-batches",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StockMovementBatchResult | None:
    if response.status_code == 200:
        response_200 = StockMovementBatchResult.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[StockMovementBatchResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: StockMovementBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockMovementBatchResult]:
    """Sync an offline queue (up to 500 movements, in recorded order). Each item is recorded, recognised as
    a duplicate, or rejected on its own; one bad item never blocks the rest

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockMovementBatch): An offline queue, in the order it was recorded. Each item is
            processed on its own.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockMovementBatchResult]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_connection=tubebe_connection,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: StockMovementBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockMovementBatchResult | None:
    """Sync an offline queue (up to 500 movements, in recorded order). Each item is recorded, recognised as
    a duplicate, or rejected on its own; one bad item never blocks the rest

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockMovementBatch): An offline queue, in the order it was recorded. Each item is
            processed on its own.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockMovementBatchResult
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_connection=tubebe_connection,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: StockMovementBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockMovementBatchResult]:
    """Sync an offline queue (up to 500 movements, in recorded order). Each item is recorded, recognised as
    a duplicate, or rejected on its own; one bad item never blocks the rest

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockMovementBatch): An offline queue, in the order it was recorded. Each item is
            processed on its own.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockMovementBatchResult]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_connection=tubebe_connection,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: StockMovementBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockMovementBatchResult | None:
    """Sync an offline queue (up to 500 movements, in recorded order). Each item is recorded, recognised as
    a duplicate, or rejected on its own; one bad item never blocks the rest

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockMovementBatch): An offline queue, in the order it was recorded. Each item is
            processed on its own.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockMovementBatchResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_connection=tubebe_connection,
            tubebe_version=tubebe_version,
        )
    ).parsed
