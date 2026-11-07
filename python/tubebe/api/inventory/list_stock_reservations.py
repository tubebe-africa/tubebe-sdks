# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_stock_reservations_status import (
    ListStockReservationsStatus,
)
from ...models.stock_reservation_list import StockReservationList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListStockReservationsStatus | Unset = UNSET,
    location_id: str | Unset = UNSET,
    order_id: str | Unset = UNSET,
    order_line_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["location_id"] = location_id

    params["order_id"] = order_id

    params["order_line_id"] = order_line_id

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/inventory/reservations",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StockReservationList | None:
    if response.status_code == 200:
        response_200 = StockReservationList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[StockReservationList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListStockReservationsStatus | Unset = UNSET,
    location_id: str | Unset = UNSET,
    order_id: str | Unset = UNSET,
    order_line_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockReservationList]:
    """Reservations holding stock at your outlets

    Args:
        status (ListStockReservationsStatus | Unset):
        location_id (str | Unset):
        order_id (str | Unset):
        order_line_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockReservationList]
    """

    kwargs = _get_kwargs(
        status=status,
        location_id=location_id,
        order_id=order_id,
        order_line_id=order_line_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    status: ListStockReservationsStatus | Unset = UNSET,
    location_id: str | Unset = UNSET,
    order_id: str | Unset = UNSET,
    order_line_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockReservationList | None:
    """Reservations holding stock at your outlets

    Args:
        status (ListStockReservationsStatus | Unset):
        location_id (str | Unset):
        order_id (str | Unset):
        order_line_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockReservationList
    """

    return sync_detailed(
        client=client,
        status=status,
        location_id=location_id,
        order_id=order_id,
        order_line_id=order_line_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListStockReservationsStatus | Unset = UNSET,
    location_id: str | Unset = UNSET,
    order_id: str | Unset = UNSET,
    order_line_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockReservationList]:
    """Reservations holding stock at your outlets

    Args:
        status (ListStockReservationsStatus | Unset):
        location_id (str | Unset):
        order_id (str | Unset):
        order_line_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockReservationList]
    """

    kwargs = _get_kwargs(
        status=status,
        location_id=location_id,
        order_id=order_id,
        order_line_id=order_line_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListStockReservationsStatus | Unset = UNSET,
    location_id: str | Unset = UNSET,
    order_id: str | Unset = UNSET,
    order_line_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockReservationList | None:
    """Reservations holding stock at your outlets

    Args:
        status (ListStockReservationsStatus | Unset):
        location_id (str | Unset):
        order_id (str | Unset):
        order_line_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockReservationList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            location_id=location_id,
            order_id=order_id,
            order_line_id=order_line_id,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
