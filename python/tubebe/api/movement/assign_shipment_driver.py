# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.shipment import Shipment
from ...models.shipment_assign_driver import ShipmentAssignDriver
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shipment_id: str,
    *,
    body: ShipmentAssignDriver,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/shipments/{shipment_id}/assign-driver".format(
            shipment_id=quote(str(shipment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Shipment | None:
    if response.status_code == 200:
        response_200 = Shipment.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Shipment]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shipment_id: str,
    *,
    client: AuthenticatedClient,
    body: ShipmentAssignDriver,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Shipment]:
    """Assign, change or remove the shipment's driver (emits shipment.driver_assigned or
    shipment.driver_unassigned)

     By the organisation that drives the shipment: its carrier, or its shipper when no carrier is named
    (any other party gets 403 `not_permitted`), until it is delivered or cancelled (409
    `invalid_state`). member_id is an active member of your organisation holding the driver role (GET
    /people/drivers; 422 `not_found` or `not_a_driver` otherwise); null removes the driver. Posting the
    driver already assigned changes nothing and emits no event. That person then sees the shipment in
    Tubebe Driver; the shipper and the consignee see only that a driver is assigned (driver_assigned),
    never who.

    Args:
        shipment_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ShipmentAssignDriver):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Shipment]
    """

    kwargs = _get_kwargs(
        shipment_id=shipment_id,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shipment_id: str,
    *,
    client: AuthenticatedClient,
    body: ShipmentAssignDriver,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Shipment | None:
    """Assign, change or remove the shipment's driver (emits shipment.driver_assigned or
    shipment.driver_unassigned)

     By the organisation that drives the shipment: its carrier, or its shipper when no carrier is named
    (any other party gets 403 `not_permitted`), until it is delivered or cancelled (409
    `invalid_state`). member_id is an active member of your organisation holding the driver role (GET
    /people/drivers; 422 `not_found` or `not_a_driver` otherwise); null removes the driver. Posting the
    driver already assigned changes nothing and emits no event. That person then sees the shipment in
    Tubebe Driver; the shipper and the consignee see only that a driver is assigned (driver_assigned),
    never who.

    Args:
        shipment_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ShipmentAssignDriver):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Shipment
    """

    return sync_detailed(
        shipment_id=shipment_id,
        client=client,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    shipment_id: str,
    *,
    client: AuthenticatedClient,
    body: ShipmentAssignDriver,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Shipment]:
    """Assign, change or remove the shipment's driver (emits shipment.driver_assigned or
    shipment.driver_unassigned)

     By the organisation that drives the shipment: its carrier, or its shipper when no carrier is named
    (any other party gets 403 `not_permitted`), until it is delivered or cancelled (409
    `invalid_state`). member_id is an active member of your organisation holding the driver role (GET
    /people/drivers; 422 `not_found` or `not_a_driver` otherwise); null removes the driver. Posting the
    driver already assigned changes nothing and emits no event. That person then sees the shipment in
    Tubebe Driver; the shipper and the consignee see only that a driver is assigned (driver_assigned),
    never who.

    Args:
        shipment_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ShipmentAssignDriver):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Shipment]
    """

    kwargs = _get_kwargs(
        shipment_id=shipment_id,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shipment_id: str,
    *,
    client: AuthenticatedClient,
    body: ShipmentAssignDriver,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Shipment | None:
    """Assign, change or remove the shipment's driver (emits shipment.driver_assigned or
    shipment.driver_unassigned)

     By the organisation that drives the shipment: its carrier, or its shipper when no carrier is named
    (any other party gets 403 `not_permitted`), until it is delivered or cancelled (409
    `invalid_state`). member_id is an active member of your organisation holding the driver role (GET
    /people/drivers; 422 `not_found` or `not_a_driver` otherwise); null removes the driver. Posting the
    driver already assigned changes nothing and emits no event. That person then sees the shipment in
    Tubebe Driver; the shipper and the consignee see only that a driver is assigned (driver_assigned),
    never who.

    Args:
        shipment_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ShipmentAssignDriver):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Shipment
    """

    return (
        await asyncio_detailed(
            shipment_id=shipment_id,
            client=client,
            body=body,
            if_match=if_match,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
