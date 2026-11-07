# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stock_item import StockItem
from ...models.stock_item_update import StockItemUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    stock_item_id: str,
    *,
    body: StockItemUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/inventory/stock-items/{stock_item_id}".format(
            stock_item_id=quote(str(stock_item_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StockItem | None:
    if response.status_code == 200:
        response_200 = StockItem.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[StockItem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    stock_item_id: str,
    *,
    client: AuthenticatedClient,
    body: StockItemUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockItem]:
    """Set or remove the reorder point (emits stock_item.below_reorder_point when it crosses)

    Args:
        stock_item_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (StockItemUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockItem]
    """

    kwargs = _get_kwargs(
        stock_item_id=stock_item_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    stock_item_id: str,
    *,
    client: AuthenticatedClient,
    body: StockItemUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockItem | None:
    """Set or remove the reorder point (emits stock_item.below_reorder_point when it crosses)

    Args:
        stock_item_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (StockItemUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockItem
    """

    return sync_detailed(
        stock_item_id=stock_item_id,
        client=client,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    stock_item_id: str,
    *,
    client: AuthenticatedClient,
    body: StockItemUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockItem]:
    """Set or remove the reorder point (emits stock_item.below_reorder_point when it crosses)

    Args:
        stock_item_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (StockItemUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockItem]
    """

    kwargs = _get_kwargs(
        stock_item_id=stock_item_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    stock_item_id: str,
    *,
    client: AuthenticatedClient,
    body: StockItemUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockItem | None:
    """Set or remove the reorder point (emits stock_item.below_reorder_point when it crosses)

    Args:
        stock_item_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (StockItemUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockItem
    """

    return (
        await asyncio_detailed(
            stock_item_id=stock_item_id,
            client=client,
            body=body,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
