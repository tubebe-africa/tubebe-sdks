# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.tracking_session import TrackingSession
from ...models.tracking_session_start import TrackingSessionStart
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shipment_id: str,
    *,
    body: TrackingSessionStart | Unset = UNSET,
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
        "url": "/shipments/{shipment_id}/tracking-session".format(
            shipment_id=quote(str(shipment_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> TrackingSession | None:
    if response.status_code == 201:
        response_201 = TrackingSession.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[TrackingSession]:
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
    body: TrackingSessionStart | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[TrackingSession]:
    """Start delivery, the assigned driver's live tracking session (emits shipment.tracking_started)

     By the shipment's assigned driver signed in to Tubebe Driver (anyone else gets 403 `not_permitted`),
    while the shipment is dispatched, in transit or in exception (409 `invalid_state`). The carrier must
    have switched live tracking on and confirmed the driver notice, and not switched this shipment off
    (409 `tracking_not_shared`). One open session per shipment (409 `tracking_session_open`). The
    session ends at proof of delivery, Stop, cancellation, the carrier switching sharing off, or 12
    hours after it started. Tubebe Driver only in v1: any other client (a third-party app, API key,
    connector, AI agent, or Tubebe's own chat channels) gets 403 `tracking_first_party_only`; later
    phases may certify carrier TMS and GPS integrations through Connect. Behind movement_live_tracking
    (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingSessionStart | Unset): No fields; the session belongs to the shipment and
            its assigned driver.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TrackingSession]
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
    body: TrackingSessionStart | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> TrackingSession | None:
    """Start delivery, the assigned driver's live tracking session (emits shipment.tracking_started)

     By the shipment's assigned driver signed in to Tubebe Driver (anyone else gets 403 `not_permitted`),
    while the shipment is dispatched, in transit or in exception (409 `invalid_state`). The carrier must
    have switched live tracking on and confirmed the driver notice, and not switched this shipment off
    (409 `tracking_not_shared`). One open session per shipment (409 `tracking_session_open`). The
    session ends at proof of delivery, Stop, cancellation, the carrier switching sharing off, or 12
    hours after it started. Tubebe Driver only in v1: any other client (a third-party app, API key,
    connector, AI agent, or Tubebe's own chat channels) gets 403 `tracking_first_party_only`; later
    phases may certify carrier TMS and GPS integrations through Connect. Behind movement_live_tracking
    (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingSessionStart | Unset): No fields; the session belongs to the shipment and
            its assigned driver.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TrackingSession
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
    body: TrackingSessionStart | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[TrackingSession]:
    """Start delivery, the assigned driver's live tracking session (emits shipment.tracking_started)

     By the shipment's assigned driver signed in to Tubebe Driver (anyone else gets 403 `not_permitted`),
    while the shipment is dispatched, in transit or in exception (409 `invalid_state`). The carrier must
    have switched live tracking on and confirmed the driver notice, and not switched this shipment off
    (409 `tracking_not_shared`). One open session per shipment (409 `tracking_session_open`). The
    session ends at proof of delivery, Stop, cancellation, the carrier switching sharing off, or 12
    hours after it started. Tubebe Driver only in v1: any other client (a third-party app, API key,
    connector, AI agent, or Tubebe's own chat channels) gets 403 `tracking_first_party_only`; later
    phases may certify carrier TMS and GPS integrations through Connect. Behind movement_live_tracking
    (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingSessionStart | Unset): No fields; the session belongs to the shipment and
            its assigned driver.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TrackingSession]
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
    body: TrackingSessionStart | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> TrackingSession | None:
    """Start delivery, the assigned driver's live tracking session (emits shipment.tracking_started)

     By the shipment's assigned driver signed in to Tubebe Driver (anyone else gets 403 `not_permitted`),
    while the shipment is dispatched, in transit or in exception (409 `invalid_state`). The carrier must
    have switched live tracking on and confirmed the driver notice, and not switched this shipment off
    (409 `tracking_not_shared`). One open session per shipment (409 `tracking_session_open`). The
    session ends at proof of delivery, Stop, cancellation, the carrier switching sharing off, or 12
    hours after it started. Tubebe Driver only in v1: any other client (a third-party app, API key,
    connector, AI agent, or Tubebe's own chat channels) gets 403 `tracking_first_party_only`; later
    phases may certify carrier TMS and GPS integrations through Connect. Behind movement_live_tracking
    (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (TrackingSessionStart | Unset): No fields; the session belongs to the shipment and
            its assigned driver.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TrackingSession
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
