# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stock_movement import StockMovement
from ...models.stock_movement_create import StockMovementCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: StockMovementCreate,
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
        "url": "/inventory/movements",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StockMovement | None:
    if response.status_code == 200:
        response_200 = StockMovement.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = StockMovement.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[StockMovement]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: StockMovementCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockMovement]:
    """Record one stock movement. Resending an operation_id returns the original movement (200); reusing it
    with different content is 409 operation_id_reused. May emit stock_item.below_reorder_point and
    inventory_exception.raised

     At an outlet whose stock of record is an external system only writes through that system's
    connection (Tubebe-Connection) are accepted: anything else is 409 stock_of_record_external, another
    connection 409 not_the_authority; while its stock of record is being switched every write is 409
    stock_authority_switching. A count from the outlet's connection that differs from the synced ledger
    beyond its drift tolerance raises the inventory exception external_drift.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockMovementCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockMovement]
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
    body: StockMovementCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockMovement | None:
    """Record one stock movement. Resending an operation_id returns the original movement (200); reusing it
    with different content is 409 operation_id_reused. May emit stock_item.below_reorder_point and
    inventory_exception.raised

     At an outlet whose stock of record is an external system only writes through that system's
    connection (Tubebe-Connection) are accepted: anything else is 409 stock_of_record_external, another
    connection 409 not_the_authority; while its stock of record is being switched every write is 409
    stock_authority_switching. A count from the outlet's connection that differs from the synced ledger
    beyond its drift tolerance raises the inventory exception external_drift.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockMovementCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockMovement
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
    body: StockMovementCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockMovement]:
    """Record one stock movement. Resending an operation_id returns the original movement (200); reusing it
    with different content is 409 operation_id_reused. May emit stock_item.below_reorder_point and
    inventory_exception.raised

     At an outlet whose stock of record is an external system only writes through that system's
    connection (Tubebe-Connection) are accepted: anything else is 409 stock_of_record_external, another
    connection 409 not_the_authority; while its stock of record is being switched every write is 409
    stock_authority_switching. A count from the outlet's connection that differs from the synced ledger
    beyond its drift tolerance raises the inventory exception external_drift.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockMovementCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockMovement]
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
    body: StockMovementCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockMovement | None:
    """Record one stock movement. Resending an operation_id returns the original movement (200); reusing it
    with different content is 409 operation_id_reused. May emit stock_item.below_reorder_point and
    inventory_exception.raised

     At an outlet whose stock of record is an external system only writes through that system's
    connection (Tubebe-Connection) are accepted: anything else is 409 stock_of_record_external, another
    connection 409 not_the_authority; while its stock of record is being switched every write is 409
    stock_authority_switching. A count from the outlet's connection that differs from the synced ledger
    beyond its drift tolerance raises the inventory exception external_drift.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockMovementCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockMovement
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
