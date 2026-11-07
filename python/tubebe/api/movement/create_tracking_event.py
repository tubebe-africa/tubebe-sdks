# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.shipment import Shipment
from ...models.tracking_event_create import TrackingEventCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shipment_id: str,
    *,
    body: TrackingEventCreate,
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
        "url": "/shipments/{shipment_id}/tracking-events".format(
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
    if response.status_code == 201:
        response_201 = Shipment.from_dict(response.json())

        return response_201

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
    body: TrackingEventCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Shipment]:
    """Report progress as the carrier or the shipper (emits shipment.in_transit, shipment.delayed or
    shipment.exception)

     For a shipment between dispatch and delivery. While your account is suspended you may still report
    progress on a shipment you carry (or ship with no carrier named) whose dispatch Tubebe recorded
    before the suspension took effect, to finish deliveries already on the road; any other shipment is
    refused with 403 account_suspended. A terminated account is refused (403 account_terminated).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingEventCreate): in_transit moves a dispatched (or exception) shipment to
            in_transit; delayed keeps the status (a dispatched one becomes in_transit); exception puts
            it in exception. delayed and exception need a reason.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Shipment]
    """

    kwargs = _get_kwargs(
        shipment_id=shipment_id,
        body=body,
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
    body: TrackingEventCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Shipment | None:
    """Report progress as the carrier or the shipper (emits shipment.in_transit, shipment.delayed or
    shipment.exception)

     For a shipment between dispatch and delivery. While your account is suspended you may still report
    progress on a shipment you carry (or ship with no carrier named) whose dispatch Tubebe recorded
    before the suspension took effect, to finish deliveries already on the road; any other shipment is
    refused with 403 account_suspended. A terminated account is refused (403 account_terminated).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingEventCreate): in_transit moves a dispatched (or exception) shipment to
            in_transit; delayed keeps the status (a dispatched one becomes in_transit); exception puts
            it in exception. delayed and exception need a reason.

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
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    shipment_id: str,
    *,
    client: AuthenticatedClient,
    body: TrackingEventCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Shipment]:
    """Report progress as the carrier or the shipper (emits shipment.in_transit, shipment.delayed or
    shipment.exception)

     For a shipment between dispatch and delivery. While your account is suspended you may still report
    progress on a shipment you carry (or ship with no carrier named) whose dispatch Tubebe recorded
    before the suspension took effect, to finish deliveries already on the road; any other shipment is
    refused with 403 account_suspended. A terminated account is refused (403 account_terminated).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingEventCreate): in_transit moves a dispatched (or exception) shipment to
            in_transit; delayed keeps the status (a dispatched one becomes in_transit); exception puts
            it in exception. delayed and exception need a reason.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Shipment]
    """

    kwargs = _get_kwargs(
        shipment_id=shipment_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shipment_id: str,
    *,
    client: AuthenticatedClient,
    body: TrackingEventCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Shipment | None:
    """Report progress as the carrier or the shipper (emits shipment.in_transit, shipment.delayed or
    shipment.exception)

     For a shipment between dispatch and delivery. While your account is suspended you may still report
    progress on a shipment you carry (or ship with no carrier named) whose dispatch Tubebe recorded
    before the suspension took effect, to finish deliveries already on the road; any other shipment is
    refused with 403 account_suspended. A terminated account is refused (403 account_terminated).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingEventCreate): in_transit moves a dispatched (or exception) shipment to
            in_transit; delayed keeps the status (a dispatched one becomes in_transit); exception puts
            it in exception. delayed and exception need a reason.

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
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
