# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delivery_price_calculation import DeliveryPriceCalculation
from ...models.delivery_price_calculation_create import DeliveryPriceCalculationCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DeliveryPriceCalculationCreate,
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
        "url": "/delivery-price-calculations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeliveryPriceCalculation | None:
    if response.status_code == 201:
        response_201 = DeliveryPriceCalculation.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DeliveryPriceCalculation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: DeliveryPriceCalculationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[DeliveryPriceCalculation]:
    """Price a delivery with your own rate card

     Uses the current version of the card named (rate_card_id) or of your active card for vehicle_type.
    Origin and destination are each a location you can see that has coordinates, or a coordinate pair of
    your own. Distance and driving time come from the routing service (distance_basis road) or, without
    it or when it does not answer in 800 ms, the straight-line estimate (great-circle distance × 1.3 at
    25 km/h; distance_basis straight_line, with fallback_reason). Each line of the breakdown states its
    rule; VAT at 16 % is added only when your organisation is VAT-registered. The calculation is
    recorded for your own audit (who, when, the inputs, the card version and the result) and is never
    shown to anyone else. A load the card cannot price (above its highest band with no per-kg or per-m³
    rate) answers 422. Behind flow_carrier_rate_cards.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeliveryPriceCalculationCreate): Name the card (rate_card_id) or the vehicle type
            (your active card for it), not both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryPriceCalculation]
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
    body: DeliveryPriceCalculationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> DeliveryPriceCalculation | None:
    """Price a delivery with your own rate card

     Uses the current version of the card named (rate_card_id) or of your active card for vehicle_type.
    Origin and destination are each a location you can see that has coordinates, or a coordinate pair of
    your own. Distance and driving time come from the routing service (distance_basis road) or, without
    it or when it does not answer in 800 ms, the straight-line estimate (great-circle distance × 1.3 at
    25 km/h; distance_basis straight_line, with fallback_reason). Each line of the breakdown states its
    rule; VAT at 16 % is added only when your organisation is VAT-registered. The calculation is
    recorded for your own audit (who, when, the inputs, the card version and the result) and is never
    shown to anyone else. A load the card cannot price (above its highest band with no per-kg or per-m³
    rate) answers 422. Behind flow_carrier_rate_cards.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeliveryPriceCalculationCreate): Name the card (rate_card_id) or the vehicle type
            (your active card for it), not both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeliveryPriceCalculation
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
    body: DeliveryPriceCalculationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[DeliveryPriceCalculation]:
    """Price a delivery with your own rate card

     Uses the current version of the card named (rate_card_id) or of your active card for vehicle_type.
    Origin and destination are each a location you can see that has coordinates, or a coordinate pair of
    your own. Distance and driving time come from the routing service (distance_basis road) or, without
    it or when it does not answer in 800 ms, the straight-line estimate (great-circle distance × 1.3 at
    25 km/h; distance_basis straight_line, with fallback_reason). Each line of the breakdown states its
    rule; VAT at 16 % is added only when your organisation is VAT-registered. The calculation is
    recorded for your own audit (who, when, the inputs, the card version and the result) and is never
    shown to anyone else. A load the card cannot price (above its highest band with no per-kg or per-m³
    rate) answers 422. Behind flow_carrier_rate_cards.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeliveryPriceCalculationCreate): Name the card (rate_card_id) or the vehicle type
            (your active card for it), not both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryPriceCalculation]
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
    body: DeliveryPriceCalculationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> DeliveryPriceCalculation | None:
    """Price a delivery with your own rate card

     Uses the current version of the card named (rate_card_id) or of your active card for vehicle_type.
    Origin and destination are each a location you can see that has coordinates, or a coordinate pair of
    your own. Distance and driving time come from the routing service (distance_basis road) or, without
    it or when it does not answer in 800 ms, the straight-line estimate (great-circle distance × 1.3 at
    25 km/h; distance_basis straight_line, with fallback_reason). Each line of the breakdown states its
    rule; VAT at 16 % is added only when your organisation is VAT-registered. The calculation is
    recorded for your own audit (who, when, the inputs, the card version and the result) and is never
    shown to anyone else. A load the card cannot price (above its highest band with no per-kg or per-m³
    rate) answers 422. Behind flow_carrier_rate_cards.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeliveryPriceCalculationCreate): Name the card (rate_card_id) or the vehicle type
            (your active card for it), not both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeliveryPriceCalculation
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
