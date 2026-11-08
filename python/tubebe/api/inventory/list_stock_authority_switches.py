# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stock_authority_switch_list import StockAuthoritySwitchList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    location_id: str,
    *,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/locations/{location_id}/stock-authority-switches".format(
            location_id=quote(str(location_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StockAuthoritySwitchList | None:
    if response.status_code == 200:
        response_200 = StockAuthoritySwitchList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[StockAuthoritySwitchList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    location_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockAuthoritySwitchList]:
    """An outlet's stock-authority switches (its history, oldest first)

     Your own outlets only (another organisation's location is 404). While connector_kit_enabled is off
    for your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        location_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockAuthoritySwitchList]
    """

    kwargs = _get_kwargs(
        location_id=location_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    location_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockAuthoritySwitchList | None:
    """An outlet's stock-authority switches (its history, oldest first)

     Your own outlets only (another organisation's location is 404). While connector_kit_enabled is off
    for your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        location_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockAuthoritySwitchList
    """

    return sync_detailed(
        location_id=location_id,
        client=client,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    location_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockAuthoritySwitchList]:
    """An outlet's stock-authority switches (its history, oldest first)

     Your own outlets only (another organisation's location is 404). While connector_kit_enabled is off
    for your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        location_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockAuthoritySwitchList]
    """

    kwargs = _get_kwargs(
        location_id=location_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    location_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockAuthoritySwitchList | None:
    """An outlet's stock-authority switches (its history, oldest first)

     Your own outlets only (another organisation's location is 404). While connector_kit_enabled is off
    for your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        location_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockAuthoritySwitchList
    """

    return (
        await asyncio_detailed(
            location_id=location_id,
            client=client,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
