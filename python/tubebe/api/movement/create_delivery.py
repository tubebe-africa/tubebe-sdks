# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delivery import Delivery
from ...models.delivery_create import DeliveryCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DeliveryCreate,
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
        "url": "/deliveries",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Delivery | None:
    if response.status_code == 201:
        response_201 = Delivery.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Delivery]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: DeliveryCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Delivery]:
    """Record the handover with proof (emits delivery.completed, a billable milestone, or delivery.failed)

     Any party of a dispatched shipment records it: completed, partially_completed or failed. A completed
    delivery without lines receives what the despatch lines carried, or, for a shipment without despatch
    lines, everything outstanding on its orders: refused with 422 lines_required while another shipment
    of those orders is open (DS-278; list the lines received, with status partially_completed for a
    shortfall; Shipment.open_order_lines lists what is open). A delivery for an order that is no longer
    open adds nothing to it. Deliveries already on the road never stop: while your account is suspended
    you may still record the delivery (any outcome) of a shipment you carry, or ship with no carrier
    named, whose dispatch Tubebe recorded before the suspension took effect. Any other shipment is
    refused with 403 account_suspended, as are new shipments, dispatches and every other write. The call
    is audited with the exemption. A terminated account is refused (403 account_terminated); a
    restricted one delivers as usual.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeliveryCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Delivery]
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
    body: DeliveryCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Delivery | None:
    """Record the handover with proof (emits delivery.completed, a billable milestone, or delivery.failed)

     Any party of a dispatched shipment records it: completed, partially_completed or failed. A completed
    delivery without lines receives what the despatch lines carried, or, for a shipment without despatch
    lines, everything outstanding on its orders: refused with 422 lines_required while another shipment
    of those orders is open (DS-278; list the lines received, with status partially_completed for a
    shortfall; Shipment.open_order_lines lists what is open). A delivery for an order that is no longer
    open adds nothing to it. Deliveries already on the road never stop: while your account is suspended
    you may still record the delivery (any outcome) of a shipment you carry, or ship with no carrier
    named, whose dispatch Tubebe recorded before the suspension took effect. Any other shipment is
    refused with 403 account_suspended, as are new shipments, dispatches and every other write. The call
    is audited with the exemption. A terminated account is refused (403 account_terminated); a
    restricted one delivers as usual.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeliveryCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Delivery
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
    body: DeliveryCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Delivery]:
    """Record the handover with proof (emits delivery.completed, a billable milestone, or delivery.failed)

     Any party of a dispatched shipment records it: completed, partially_completed or failed. A completed
    delivery without lines receives what the despatch lines carried, or, for a shipment without despatch
    lines, everything outstanding on its orders: refused with 422 lines_required while another shipment
    of those orders is open (DS-278; list the lines received, with status partially_completed for a
    shortfall; Shipment.open_order_lines lists what is open). A delivery for an order that is no longer
    open adds nothing to it. Deliveries already on the road never stop: while your account is suspended
    you may still record the delivery (any outcome) of a shipment you carry, or ship with no carrier
    named, whose dispatch Tubebe recorded before the suspension took effect. Any other shipment is
    refused with 403 account_suspended, as are new shipments, dispatches and every other write. The call
    is audited with the exemption. A terminated account is refused (403 account_terminated); a
    restricted one delivers as usual.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeliveryCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Delivery]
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
    body: DeliveryCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Delivery | None:
    """Record the handover with proof (emits delivery.completed, a billable milestone, or delivery.failed)

     Any party of a dispatched shipment records it: completed, partially_completed or failed. A completed
    delivery without lines receives what the despatch lines carried, or, for a shipment without despatch
    lines, everything outstanding on its orders: refused with 422 lines_required while another shipment
    of those orders is open (DS-278; list the lines received, with status partially_completed for a
    shortfall; Shipment.open_order_lines lists what is open). A delivery for an order that is no longer
    open adds nothing to it. Deliveries already on the road never stop: while your account is suspended
    you may still record the delivery (any outcome) of a shipment you carry, or ship with no carrier
    named, whose dispatch Tubebe recorded before the suspension took effect. Any other shipment is
    refused with 403 account_suspended, as are new shipments, dispatches and every other write. The call
    is audited with the exemption. A terminated account is refused (403 account_terminated); a
    restricted one delivers as usual.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeliveryCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Delivery
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
