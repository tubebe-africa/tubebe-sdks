# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.carriage_quote_list import CarriageQuoteList
from ...models.carriage_quote_status import (
    CarriageQuoteStatus,
)
from ...models.list_carriage_quotes_role import (
    ListCarriageQuotesRole,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    shipment_id: str | Unset = UNSET,
    status: CarriageQuoteStatus | Unset = UNSET,
    role: ListCarriageQuotesRole | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["shipment_id"] = shipment_id

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_role: str | Unset = UNSET
    if not isinstance(role, Unset):
        json_role = role

    params["role"] = json_role

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/carriage-quotes",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CarriageQuoteList | None:
    if response.status_code == 200:
        response_200 = CarriageQuoteList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CarriageQuoteList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    shipment_id: str | Unset = UNSET,
    status: CarriageQuoteStatus | Unset = UNSET,
    role: ListCarriageQuotesRole | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CarriageQuoteList]:
    """Your carriage quotes, as the shipper or the carrier

     Newest first. Only quotes for shipments you ship or carry, and only between the shipment's shipper
    and carrier: a consignee and any other organisation see none. Nothing is ranked or compared. Behind
    flow_carrier_rate_cards (404 as an unknown path while off). A person whose only role is driver gets
    403 `not_permitted`.

    Args:
        shipment_id (str | Unset):
        status (CarriageQuoteStatus | Unset): requested (no price yet), sent (priced by the
            carrier), accepted, declined (by the shipper), withdrawn (by the carrier), superseded (the
            carrier sent a revision), expired (a sent quote whose valid_until has passed). Clients
            must tolerate new values.
        role (ListCarriageQuotesRole | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CarriageQuoteList]
    """

    kwargs = _get_kwargs(
        shipment_id=shipment_id,
        status=status,
        role=role,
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
    shipment_id: str | Unset = UNSET,
    status: CarriageQuoteStatus | Unset = UNSET,
    role: ListCarriageQuotesRole | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CarriageQuoteList | None:
    """Your carriage quotes, as the shipper or the carrier

     Newest first. Only quotes for shipments you ship or carry, and only between the shipment's shipper
    and carrier: a consignee and any other organisation see none. Nothing is ranked or compared. Behind
    flow_carrier_rate_cards (404 as an unknown path while off). A person whose only role is driver gets
    403 `not_permitted`.

    Args:
        shipment_id (str | Unset):
        status (CarriageQuoteStatus | Unset): requested (no price yet), sent (priced by the
            carrier), accepted, declined (by the shipper), withdrawn (by the carrier), superseded (the
            carrier sent a revision), expired (a sent quote whose valid_until has passed). Clients
            must tolerate new values.
        role (ListCarriageQuotesRole | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CarriageQuoteList
    """

    return sync_detailed(
        client=client,
        shipment_id=shipment_id,
        status=status,
        role=role,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    shipment_id: str | Unset = UNSET,
    status: CarriageQuoteStatus | Unset = UNSET,
    role: ListCarriageQuotesRole | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CarriageQuoteList]:
    """Your carriage quotes, as the shipper or the carrier

     Newest first. Only quotes for shipments you ship or carry, and only between the shipment's shipper
    and carrier: a consignee and any other organisation see none. Nothing is ranked or compared. Behind
    flow_carrier_rate_cards (404 as an unknown path while off). A person whose only role is driver gets
    403 `not_permitted`.

    Args:
        shipment_id (str | Unset):
        status (CarriageQuoteStatus | Unset): requested (no price yet), sent (priced by the
            carrier), accepted, declined (by the shipper), withdrawn (by the carrier), superseded (the
            carrier sent a revision), expired (a sent quote whose valid_until has passed). Clients
            must tolerate new values.
        role (ListCarriageQuotesRole | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CarriageQuoteList]
    """

    kwargs = _get_kwargs(
        shipment_id=shipment_id,
        status=status,
        role=role,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    shipment_id: str | Unset = UNSET,
    status: CarriageQuoteStatus | Unset = UNSET,
    role: ListCarriageQuotesRole | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CarriageQuoteList | None:
    """Your carriage quotes, as the shipper or the carrier

     Newest first. Only quotes for shipments you ship or carry, and only between the shipment's shipper
    and carrier: a consignee and any other organisation see none. Nothing is ranked or compared. Behind
    flow_carrier_rate_cards (404 as an unknown path while off). A person whose only role is driver gets
    403 `not_permitted`.

    Args:
        shipment_id (str | Unset):
        status (CarriageQuoteStatus | Unset): requested (no price yet), sent (priced by the
            carrier), accepted, declined (by the shipper), withdrawn (by the carrier), superseded (the
            carrier sent a revision), expired (a sent quote whose valid_until has passed). Clients
            must tolerate new values.
        role (ListCarriageQuotesRole | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CarriageQuoteList
    """

    return (
        await asyncio_detailed(
            client=client,
            shipment_id=shipment_id,
            status=status,
            role=role,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
