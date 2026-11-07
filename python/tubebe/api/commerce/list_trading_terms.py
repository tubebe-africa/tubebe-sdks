# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_trading_terms_role import (
    ListTradingTermsRole,
)
from ...models.list_trading_terms_status import (
    ListTradingTermsStatus,
)
from ...models.trading_terms_list import TradingTermsList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    role: ListTradingTermsRole | Unset = UNSET,
    status: ListTradingTermsStatus | Unset = UNSET,
    buyer_id: str | Unset = UNSET,
    supplier_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_role: str | Unset = UNSET
    if not isinstance(role, Unset):
        json_role = role

    params["role"] = json_role

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["buyer_id"] = buyer_id

    params["supplier_id"] = supplier_id

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/trading-terms",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> TradingTermsList | None:
    if response.status_code == 200:
        response_200 = TradingTermsList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[TradingTermsList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    role: ListTradingTermsRole | Unset = UNSET,
    status: ListTradingTermsStatus | Unset = UNSET,
    buyer_id: str | Unset = UNSET,
    supplier_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[TradingTermsList]:
    """Trading terms you set as supplier or that apply to you as buyer

    Args:
        role (ListTradingTermsRole | Unset):
        status (ListTradingTermsStatus | Unset):
        buyer_id (str | Unset):
        supplier_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TradingTermsList]
    """

    kwargs = _get_kwargs(
        role=role,
        status=status,
        buyer_id=buyer_id,
        supplier_id=supplier_id,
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
    role: ListTradingTermsRole | Unset = UNSET,
    status: ListTradingTermsStatus | Unset = UNSET,
    buyer_id: str | Unset = UNSET,
    supplier_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> TradingTermsList | None:
    """Trading terms you set as supplier or that apply to you as buyer

    Args:
        role (ListTradingTermsRole | Unset):
        status (ListTradingTermsStatus | Unset):
        buyer_id (str | Unset):
        supplier_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TradingTermsList
    """

    return sync_detailed(
        client=client,
        role=role,
        status=status,
        buyer_id=buyer_id,
        supplier_id=supplier_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    role: ListTradingTermsRole | Unset = UNSET,
    status: ListTradingTermsStatus | Unset = UNSET,
    buyer_id: str | Unset = UNSET,
    supplier_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[TradingTermsList]:
    """Trading terms you set as supplier or that apply to you as buyer

    Args:
        role (ListTradingTermsRole | Unset):
        status (ListTradingTermsStatus | Unset):
        buyer_id (str | Unset):
        supplier_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TradingTermsList]
    """

    kwargs = _get_kwargs(
        role=role,
        status=status,
        buyer_id=buyer_id,
        supplier_id=supplier_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    role: ListTradingTermsRole | Unset = UNSET,
    status: ListTradingTermsStatus | Unset = UNSET,
    buyer_id: str | Unset = UNSET,
    supplier_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> TradingTermsList | None:
    """Trading terms you set as supplier or that apply to you as buyer

    Args:
        role (ListTradingTermsRole | Unset):
        status (ListTradingTermsStatus | Unset):
        buyer_id (str | Unset):
        supplier_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TradingTermsList
    """

    return (
        await asyncio_detailed(
            client=client,
            role=role,
            status=status,
            buyer_id=buyer_id,
            supplier_id=supplier_id,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
