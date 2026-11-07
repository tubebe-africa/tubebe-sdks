# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stock_item_list import StockItemList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    location_id: str | Unset = UNSET,
    product_id: str | Unset = UNSET,
    below_reorder_point: bool | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["location_id"] = location_id

    params["product_id"] = product_id

    params["below_reorder_point"] = below_reorder_point

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/inventory/stock-items",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StockItemList | None:
    if response.status_code == 200:
        response_200 = StockItemList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[StockItemList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    location_id: str | Unset = UNSET,
    product_id: str | Unset = UNSET,
    below_reorder_point: bool | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockItemList]:
    """Stock balances at your outlets

    Args:
        location_id (str | Unset):
        product_id (str | Unset):
        below_reorder_point (bool | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockItemList]
    """

    kwargs = _get_kwargs(
        location_id=location_id,
        product_id=product_id,
        below_reorder_point=below_reorder_point,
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
    location_id: str | Unset = UNSET,
    product_id: str | Unset = UNSET,
    below_reorder_point: bool | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockItemList | None:
    """Stock balances at your outlets

    Args:
        location_id (str | Unset):
        product_id (str | Unset):
        below_reorder_point (bool | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockItemList
    """

    return sync_detailed(
        client=client,
        location_id=location_id,
        product_id=product_id,
        below_reorder_point=below_reorder_point,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    location_id: str | Unset = UNSET,
    product_id: str | Unset = UNSET,
    below_reorder_point: bool | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockItemList]:
    """Stock balances at your outlets

    Args:
        location_id (str | Unset):
        product_id (str | Unset):
        below_reorder_point (bool | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockItemList]
    """

    kwargs = _get_kwargs(
        location_id=location_id,
        product_id=product_id,
        below_reorder_point=below_reorder_point,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    location_id: str | Unset = UNSET,
    product_id: str | Unset = UNSET,
    below_reorder_point: bool | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockItemList | None:
    """Stock balances at your outlets

    Args:
        location_id (str | Unset):
        product_id (str | Unset):
        below_reorder_point (bool | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockItemList
    """

    return (
        await asyncio_detailed(
            client=client,
            location_id=location_id,
            product_id=product_id,
            below_reorder_point=below_reorder_point,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
