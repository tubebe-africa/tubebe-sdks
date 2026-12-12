# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.carriage_quote import CarriageQuote
from ...models.carriage_quote_request import CarriageQuoteRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CarriageQuoteRequest,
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
        "url": "/carriage-quotes",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CarriageQuote | None:
    if response.status_code == 201:
        response_201 = CarriageQuote.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: CarriageQuoteRequest,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CarriageQuote]:
    """Ask for a carriage quote for a booked shipment (no price)

     The shipment's shipper or its carrier asks; the request carries no price. One open quote (requested
    or sent) per shipment and carrier (409 `carriage_quote_open`); none once the shipment has an agreed
    carriage price (409 `carriage_price_agreed`). Emits carriage_quote.requested. Admin and Dispatch
    roles. Behind flow_carrier_rate_cards (404 as an unknown path while off). A person whose only role
    is driver gets 403 `not_permitted`.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CarriageQuoteRequest): A request carries no price.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CarriageQuote]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CarriageQuoteRequest,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CarriageQuote | None:
    """Ask for a carriage quote for a booked shipment (no price)

     The shipment's shipper or its carrier asks; the request carries no price. One open quote (requested
    or sent) per shipment and carrier (409 `carriage_quote_open`); none once the shipment has an agreed
    carriage price (409 `carriage_price_agreed`). Emits carriage_quote.requested. Admin and Dispatch
    roles. Behind flow_carrier_rate_cards (404 as an unknown path while off). A person whose only role
    is driver gets 403 `not_permitted`.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CarriageQuoteRequest): A request carries no price.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CarriageQuote
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CarriageQuoteRequest,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CarriageQuote]:
    """Ask for a carriage quote for a booked shipment (no price)

     The shipment's shipper or its carrier asks; the request carries no price. One open quote (requested
    or sent) per shipment and carrier (409 `carriage_quote_open`); none once the shipment has an agreed
    carriage price (409 `carriage_price_agreed`). Emits carriage_quote.requested. Admin and Dispatch
    roles. Behind flow_carrier_rate_cards (404 as an unknown path while off). A person whose only role
    is driver gets 403 `not_permitted`.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CarriageQuoteRequest): A request carries no price.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CarriageQuote]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CarriageQuoteRequest,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CarriageQuote | None:
    """Ask for a carriage quote for a booked shipment (no price)

     The shipment's shipper or its carrier asks; the request carries no price. One open quote (requested
    or sent) per shipment and carrier (409 `carriage_quote_open`); none once the shipment has an agreed
    carriage price (409 `carriage_price_agreed`). Emits carriage_quote.requested. Admin and Dispatch
    roles. Behind flow_carrier_rate_cards (404 as an unknown path while off). A person whose only role
    is driver gets 403 `not_permitted`.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CarriageQuoteRequest): A request carries no price.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CarriageQuote
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
