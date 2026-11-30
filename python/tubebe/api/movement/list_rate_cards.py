# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_rate_cards_status import (
    ListRateCardsStatus,
)
from ...models.rate_card_list import RateCardList
from ...models.vehicle_type import VehicleType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListRateCardsStatus | Unset = UNSET,
    vehicle_type: VehicleType | Unset = UNSET,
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

    json_vehicle_type: str | Unset = UNSET
    if not isinstance(vehicle_type, Unset):
        json_vehicle_type = vehicle_type

    params["vehicle_type"] = json_vehicle_type

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/rate-cards",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RateCardList | None:
    if response.status_code == 200:
        response_200 = RateCardList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RateCardList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListRateCardsStatus | Unset = UNSET,
    vehicle_type: VehicleType | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[RateCardList]:
    """Your rate cards (your organisation's only)

     In ID order, oldest first. Only your organisation's cards: no other organisation's rates are ever
    listed or compared. Behind flow_carrier_rate_cards (404 as an unknown path while off).

    Args:
        status (ListRateCardsStatus | Unset):
        vehicle_type (VehicleType | Unset): The vehicle a rate card is for. Clients must tolerate
            new values.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RateCardList]
    """

    kwargs = _get_kwargs(
        status=status,
        vehicle_type=vehicle_type,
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
    status: ListRateCardsStatus | Unset = UNSET,
    vehicle_type: VehicleType | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> RateCardList | None:
    """Your rate cards (your organisation's only)

     In ID order, oldest first. Only your organisation's cards: no other organisation's rates are ever
    listed or compared. Behind flow_carrier_rate_cards (404 as an unknown path while off).

    Args:
        status (ListRateCardsStatus | Unset):
        vehicle_type (VehicleType | Unset): The vehicle a rate card is for. Clients must tolerate
            new values.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RateCardList
    """

    return sync_detailed(
        client=client,
        status=status,
        vehicle_type=vehicle_type,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListRateCardsStatus | Unset = UNSET,
    vehicle_type: VehicleType | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[RateCardList]:
    """Your rate cards (your organisation's only)

     In ID order, oldest first. Only your organisation's cards: no other organisation's rates are ever
    listed or compared. Behind flow_carrier_rate_cards (404 as an unknown path while off).

    Args:
        status (ListRateCardsStatus | Unset):
        vehicle_type (VehicleType | Unset): The vehicle a rate card is for. Clients must tolerate
            new values.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RateCardList]
    """

    kwargs = _get_kwargs(
        status=status,
        vehicle_type=vehicle_type,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListRateCardsStatus | Unset = UNSET,
    vehicle_type: VehicleType | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> RateCardList | None:
    """Your rate cards (your organisation's only)

     In ID order, oldest first. Only your organisation's cards: no other organisation's rates are ever
    listed or compared. Behind flow_carrier_rate_cards (404 as an unknown path while off).

    Args:
        status (ListRateCardsStatus | Unset):
        vehicle_type (VehicleType | Unset): The vehicle a rate card is for. Clients must tolerate
            new values.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RateCardList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            vehicle_type=vehicle_type,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
