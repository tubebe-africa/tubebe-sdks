# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.shared_trade import SharedTrade
from ...types import UNSET, Response, Unset


def _get_kwargs(
    trade_id: str,
    *,
    grant_id: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["grant_id"] = grant_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shared/trades/{trade_id}".format(
            trade_id=quote(str(trade_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SharedTrade | None:
    if response.status_code == 200:
        response_200 = SharedTrade.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SharedTrade]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_id: str,
    *,
    client: AuthenticatedClient,
    grant_id: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[SharedTrade]:
    """A shared trade bundle (logged; 404 when not shared, the same as unknown)

    Args:
        trade_id (str):
        grant_id (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SharedTrade]
    """

    kwargs = _get_kwargs(
        trade_id=trade_id,
        grant_id=grant_id,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    trade_id: str,
    *,
    client: AuthenticatedClient,
    grant_id: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> SharedTrade | None:
    """A shared trade bundle (logged; 404 when not shared, the same as unknown)

    Args:
        trade_id (str):
        grant_id (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SharedTrade
    """

    return sync_detailed(
        trade_id=trade_id,
        client=client,
        grant_id=grant_id,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    trade_id: str,
    *,
    client: AuthenticatedClient,
    grant_id: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[SharedTrade]:
    """A shared trade bundle (logged; 404 when not shared, the same as unknown)

    Args:
        trade_id (str):
        grant_id (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SharedTrade]
    """

    kwargs = _get_kwargs(
        trade_id=trade_id,
        grant_id=grant_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trade_id: str,
    *,
    client: AuthenticatedClient,
    grant_id: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> SharedTrade | None:
    """A shared trade bundle (logged; 404 when not shared, the same as unknown)

    Args:
        trade_id (str):
        grant_id (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SharedTrade
    """

    return (
        await asyncio_detailed(
            trade_id=trade_id,
            client=client,
            grant_id=grant_id,
            tubebe_version=tubebe_version,
        )
    ).parsed
