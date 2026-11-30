# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.rate_card_version import RateCardVersion
from ...types import UNSET, Response, Unset


def _get_kwargs(
    rate_card_id: str,
    version: int,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/rate-cards/{rate_card_id}/versions/{version}".format(
            rate_card_id=quote(str(rate_card_id), safe=""),
            version=quote(str(version), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RateCardVersion | None:
    if response.status_code == 200:
        response_200 = RateCardVersion.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RateCardVersion]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    rate_card_id: str,
    version: int,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[RateCardVersion]:
    """One version of a rate card (read-only)

     Behind flow_carrier_rate_cards.

    Args:
        rate_card_id (str):
        version (int):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RateCardVersion]
    """

    kwargs = _get_kwargs(
        rate_card_id=rate_card_id,
        version=version,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    rate_card_id: str,
    version: int,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> RateCardVersion | None:
    """One version of a rate card (read-only)

     Behind flow_carrier_rate_cards.

    Args:
        rate_card_id (str):
        version (int):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RateCardVersion
    """

    return sync_detailed(
        rate_card_id=rate_card_id,
        version=version,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    rate_card_id: str,
    version: int,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[RateCardVersion]:
    """One version of a rate card (read-only)

     Behind flow_carrier_rate_cards.

    Args:
        rate_card_id (str):
        version (int):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RateCardVersion]
    """

    kwargs = _get_kwargs(
        rate_card_id=rate_card_id,
        version=version,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    rate_card_id: str,
    version: int,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> RateCardVersion | None:
    """One version of a rate card (read-only)

     Behind flow_carrier_rate_cards.

    Args:
        rate_card_id (str):
        version (int):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RateCardVersion
    """

    return (
        await asyncio_detailed(
            rate_card_id=rate_card_id,
            version=version,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
