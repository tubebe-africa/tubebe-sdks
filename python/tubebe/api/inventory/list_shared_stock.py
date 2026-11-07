# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.shared_stock_list import SharedStockList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    organization_id: str | Unset = UNSET,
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

    params["organization_id"] = organization_id

    params["location_id"] = location_id

    params["product_id"] = product_id

    params["below_reorder_point"] = below_reorder_point

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/inventory/shared-stock",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SharedStockList | None:
    if response.status_code == 200:
        response_200 = SharedStockList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SharedStockList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    organization_id: str | Unset = UNSET,
    location_id: str | Unset = UNSET,
    product_id: str | Unset = UNSET,
    below_reorder_point: bool | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[SharedStockList]:
    """Stock your retailers have authorised you to see (supplier view; your own products only)

    Args:
        organization_id (str | Unset):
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
        Response[SharedStockList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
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
    organization_id: str | Unset = UNSET,
    location_id: str | Unset = UNSET,
    product_id: str | Unset = UNSET,
    below_reorder_point: bool | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> SharedStockList | None:
    """Stock your retailers have authorised you to see (supplier view; your own products only)

    Args:
        organization_id (str | Unset):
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
        SharedStockList
    """

    return sync_detailed(
        client=client,
        organization_id=organization_id,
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
    organization_id: str | Unset = UNSET,
    location_id: str | Unset = UNSET,
    product_id: str | Unset = UNSET,
    below_reorder_point: bool | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[SharedStockList]:
    """Stock your retailers have authorised you to see (supplier view; your own products only)

    Args:
        organization_id (str | Unset):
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
        Response[SharedStockList]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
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
    organization_id: str | Unset = UNSET,
    location_id: str | Unset = UNSET,
    product_id: str | Unset = UNSET,
    below_reorder_point: bool | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> SharedStockList | None:
    """Stock your retailers have authorised you to see (supplier view; your own products only)

    Args:
        organization_id (str | Unset):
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
        SharedStockList
    """

    return (
        await asyncio_detailed(
            client=client,
            organization_id=organization_id,
            location_id=location_id,
            product_id=product_id,
            below_reorder_point=below_reorder_point,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
