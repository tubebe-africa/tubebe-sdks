# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.offer import Offer
from ...models.offer_update import OfferUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    offer_id: str,
    *,
    body: OfferUpdate,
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
        "url": "/offers/{offer_id}".format(
            offer_id=quote(str(offer_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Offer | None:
    if response.status_code == 200:
        response_200 = Offer.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Offer]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    offer_id: str,
    *,
    client: AuthenticatedClient,
    body: OfferUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Offer]:
    """Reprice or change an offer (supplier only; emits offer.updated)

    Args:
        offer_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (OfferUpdate): Reprice an offer or change its validity or minimum. Orders already
            placed keep their price.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Offer]
    """

    kwargs = _get_kwargs(
        offer_id=offer_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    offer_id: str,
    *,
    client: AuthenticatedClient,
    body: OfferUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Offer | None:
    """Reprice or change an offer (supplier only; emits offer.updated)

    Args:
        offer_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (OfferUpdate): Reprice an offer or change its validity or minimum. Orders already
            placed keep their price.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Offer
    """

    return sync_detailed(
        offer_id=offer_id,
        client=client,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    offer_id: str,
    *,
    client: AuthenticatedClient,
    body: OfferUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Offer]:
    """Reprice or change an offer (supplier only; emits offer.updated)

    Args:
        offer_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (OfferUpdate): Reprice an offer or change its validity or minimum. Orders already
            placed keep their price.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Offer]
    """

    kwargs = _get_kwargs(
        offer_id=offer_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    offer_id: str,
    *,
    client: AuthenticatedClient,
    body: OfferUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Offer | None:
    """Reprice or change an offer (supplier only; emits offer.updated)

    Args:
        offer_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (OfferUpdate): Reprice an offer or change its validity or minimum. Orders already
            placed keep their price.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Offer
    """

    return (
        await asyncio_detailed(
            offer_id=offer_id,
            client=client,
            body=body,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
