# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.rate_card import RateCard
from ...models.rate_card_update import RateCardUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    rate_card_id: str,
    *,
    body: RateCardUpdate,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/rate-cards/{rate_card_id}".format(
            rate_card_id=quote(str(rate_card_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RateCard | None:
    if response.status_code == 200:
        response_200 = RateCard.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RateCard]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    rate_card_id: str,
    *,
    client: AuthenticatedClient,
    body: RateCardUpdate,
    tubebe_version: str | Unset = UNSET,
) -> Response[RateCard]:
    """Rename, archive or reactivate a rate card

     The rules change only by a new version (POST /rate-cards/{rate_card_id}/versions). Reactivating a
    card while another card for its vehicle type is active answers 409 `vehicle_type_taken`. Behind
    flow_carrier_rate_cards.

    Args:
        rate_card_id (str):
        tubebe_version (str | Unset):
        body (RateCardUpdate): The name and the status only; the rules change by a new version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RateCard]
    """

    kwargs = _get_kwargs(
        rate_card_id=rate_card_id,
        body=body,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    rate_card_id: str,
    *,
    client: AuthenticatedClient,
    body: RateCardUpdate,
    tubebe_version: str | Unset = UNSET,
) -> RateCard | None:
    """Rename, archive or reactivate a rate card

     The rules change only by a new version (POST /rate-cards/{rate_card_id}/versions). Reactivating a
    card while another card for its vehicle type is active answers 409 `vehicle_type_taken`. Behind
    flow_carrier_rate_cards.

    Args:
        rate_card_id (str):
        tubebe_version (str | Unset):
        body (RateCardUpdate): The name and the status only; the rules change by a new version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RateCard
    """

    return sync_detailed(
        rate_card_id=rate_card_id,
        client=client,
        body=body,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    rate_card_id: str,
    *,
    client: AuthenticatedClient,
    body: RateCardUpdate,
    tubebe_version: str | Unset = UNSET,
) -> Response[RateCard]:
    """Rename, archive or reactivate a rate card

     The rules change only by a new version (POST /rate-cards/{rate_card_id}/versions). Reactivating a
    card while another card for its vehicle type is active answers 409 `vehicle_type_taken`. Behind
    flow_carrier_rate_cards.

    Args:
        rate_card_id (str):
        tubebe_version (str | Unset):
        body (RateCardUpdate): The name and the status only; the rules change by a new version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RateCard]
    """

    kwargs = _get_kwargs(
        rate_card_id=rate_card_id,
        body=body,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    rate_card_id: str,
    *,
    client: AuthenticatedClient,
    body: RateCardUpdate,
    tubebe_version: str | Unset = UNSET,
) -> RateCard | None:
    """Rename, archive or reactivate a rate card

     The rules change only by a new version (POST /rate-cards/{rate_card_id}/versions). Reactivating a
    card while another card for its vehicle type is active answers 409 `vehicle_type_taken`. Behind
    flow_carrier_rate_cards.

    Args:
        rate_card_id (str):
        tubebe_version (str | Unset):
        body (RateCardUpdate): The name and the status only; the rules change by a new version.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RateCard
    """

    return (
        await asyncio_detailed(
            rate_card_id=rate_card_id,
            client=client,
            body=body,
            tubebe_version=tubebe_version,
        )
    ).parsed
