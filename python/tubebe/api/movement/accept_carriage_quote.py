# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.carriage_quote import CarriageQuote
from ...types import UNSET, Response, Unset


def _get_kwargs(
    quote_id: str,
    *,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/carriage-quotes/{quote_id}/accept".format(
            quote_id=quote(str(quote_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CarriageQuote | None:
    if response.status_code == 200:
        response_200 = CarriageQuote.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CarriageQuote]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    quote_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CarriageQuote]:
    """Accept a quote, making its price the shipment's agreed carriage price (the shipper)

     The price (subtotal, VAT and its basis, total) is stored on the shipment as agreed_carriage_price
    and never changes, whatever later rate card versions say. Idempotent: accepting it again answers it
    unchanged. 409 `carriage_quote_expired` after valid_until, `carriage_quote_superseded` after a
    revision, and `carriage_price_agreed` when the shipment already has an agreed price. Emits
    carriage_quote.accepted. Behind flow_carrier_rate_cards (404 as an unknown path while off). A person
    whose only role is driver gets 403 `not_permitted`.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CarriageQuote]
    """

    kwargs = _get_kwargs(
        quote_id=quote_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    quote_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CarriageQuote | None:
    """Accept a quote, making its price the shipment's agreed carriage price (the shipper)

     The price (subtotal, VAT and its basis, total) is stored on the shipment as agreed_carriage_price
    and never changes, whatever later rate card versions say. Idempotent: accepting it again answers it
    unchanged. 409 `carriage_quote_expired` after valid_until, `carriage_quote_superseded` after a
    revision, and `carriage_price_agreed` when the shipment already has an agreed price. Emits
    carriage_quote.accepted. Behind flow_carrier_rate_cards (404 as an unknown path while off). A person
    whose only role is driver gets 403 `not_permitted`.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CarriageQuote
    """

    return sync_detailed(
        quote_id=quote_id,
        client=client,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    quote_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CarriageQuote]:
    """Accept a quote, making its price the shipment's agreed carriage price (the shipper)

     The price (subtotal, VAT and its basis, total) is stored on the shipment as agreed_carriage_price
    and never changes, whatever later rate card versions say. Idempotent: accepting it again answers it
    unchanged. 409 `carriage_quote_expired` after valid_until, `carriage_quote_superseded` after a
    revision, and `carriage_price_agreed` when the shipment already has an agreed price. Emits
    carriage_quote.accepted. Behind flow_carrier_rate_cards (404 as an unknown path while off). A person
    whose only role is driver gets 403 `not_permitted`.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CarriageQuote]
    """

    kwargs = _get_kwargs(
        quote_id=quote_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    quote_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CarriageQuote | None:
    """Accept a quote, making its price the shipment's agreed carriage price (the shipper)

     The price (subtotal, VAT and its basis, total) is stored on the shipment as agreed_carriage_price
    and never changes, whatever later rate card versions say. Idempotent: accepting it again answers it
    unchanged. 409 `carriage_quote_expired` after valid_until, `carriage_quote_superseded` after a
    revision, and `carriage_price_agreed` when the shipment already has an agreed price. Emits
    carriage_quote.accepted. Behind flow_carrier_rate_cards (404 as an unknown path while off). A person
    whose only role is driver gets 403 `not_permitted`.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CarriageQuote
    """

    return (
        await asyncio_detailed(
            quote_id=quote_id,
            client=client,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
