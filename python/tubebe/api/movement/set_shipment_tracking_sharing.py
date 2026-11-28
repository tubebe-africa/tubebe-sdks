# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.tracking_sharing import TrackingSharing
from ...models.tracking_sharing_update import TrackingSharingUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shipment_id: str,
    *,
    body: TrackingSharingUpdate,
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
        "url": "/shipments/{shipment_id}/tracking-sharing".format(
            shipment_id=quote(str(shipment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> TrackingSharing | None:
    if response.status_code == 200:
        response_200 = TrackingSharing.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[TrackingSharing]:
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
    body: TrackingSharingUpdate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[TrackingSharing]:
    """Switch live tracking off (or back on) for one shipment, as the carrier (emits
    shipment.tracking_ended when it ends a session)

     By the organisation that drives the shipment (its carrier, or its shipper when no carrier is named;
    any other party gets 403 `not_permitted`). off ends the open session (sharing_off) in the same
    transaction and hides the position from every party at once; on lifts this shipment's switch (your
    organisation's setting applies). Behind movement_live_tracking (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingSharingUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TrackingSharing]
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
    body: TrackingSharingUpdate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> TrackingSharing | None:
    """Switch live tracking off (or back on) for one shipment, as the carrier (emits
    shipment.tracking_ended when it ends a session)

     By the organisation that drives the shipment (its carrier, or its shipper when no carrier is named;
    any other party gets 403 `not_permitted`). off ends the open session (sharing_off) in the same
    transaction and hides the position from every party at once; on lifts this shipment's switch (your
    organisation's setting applies). Behind movement_live_tracking (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingSharingUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TrackingSharing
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
    body: TrackingSharingUpdate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[TrackingSharing]:
    """Switch live tracking off (or back on) for one shipment, as the carrier (emits
    shipment.tracking_ended when it ends a session)

     By the organisation that drives the shipment (its carrier, or its shipper when no carrier is named;
    any other party gets 403 `not_permitted`). off ends the open session (sharing_off) in the same
    transaction and hides the position from every party at once; on lifts this shipment's switch (your
    organisation's setting applies). Behind movement_live_tracking (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingSharingUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TrackingSharing]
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
    body: TrackingSharingUpdate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> TrackingSharing | None:
    """Switch live tracking off (or back on) for one shipment, as the carrier (emits
    shipment.tracking_ended when it ends a session)

     By the organisation that drives the shipment (its carrier, or its shipper when no carrier is named;
    any other party gets 403 `not_permitted`). off ends the open session (sharing_off) in the same
    transaction and hides the position from every party at once; on lifts this shipment's switch (your
    organisation's setting applies). Behind movement_live_tracking (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingSharingUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TrackingSharing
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
