# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.shipment_tracking import ShipmentTracking
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shipment_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shipments/{shipment_id}/tracking".format(
            shipment_id=quote(str(shipment_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ShipmentTracking | None:
    if response.status_code == 200:
        response_200 = ShipmentTracking.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ShipmentTracking]:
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
    tubebe_version: str | Unset = UNSET,
) -> Response[ShipmentTracking]:
    """The shipment's live tracking as you may see it (every party; position only as the policy allows)

     Status, milestones, an arrival estimate (labelled an estimate), freshness, precision and, only when
    the policy allows it, the driver's latest plausible position. The carrier and the shipper see a
    precise position during an open, shared session; the consignee only in the approach window (an ETA
    within 30 minutes or within 10 km of its destination; a destination without coordinates is never in
    it); anyone else sees no position. A suspect sample, or one older than 5 minutes, is never returned
    (last_update_age_seconds says how old the last one is). Decided on every read and answered with
    Cache-Control no-store: switching sharing off hides the position at once. A shipment you are not a
    party to is 404. The position is sensitive personal data: never store, log or forward it. First
    party only in v1: the position is returned only to Tubebe's own clients (the Workspace, Tubebe
    Driver and Tubebe's WhatsApp and Telegram channels); a third-party app, API key, connector or AI
    agent gets the same view (milestones, ETA window, freshness, session summary) with precision none,
    no position and position_withheld_reason third_party_client. Behind movement_live_tracking (404 as
    an unknown path while off).

    Args:
        shipment_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ShipmentTracking]
    """

    kwargs = _get_kwargs(
        shipment_id=shipment_id,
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
    tubebe_version: str | Unset = UNSET,
) -> ShipmentTracking | None:
    """The shipment's live tracking as you may see it (every party; position only as the policy allows)

     Status, milestones, an arrival estimate (labelled an estimate), freshness, precision and, only when
    the policy allows it, the driver's latest plausible position. The carrier and the shipper see a
    precise position during an open, shared session; the consignee only in the approach window (an ETA
    within 30 minutes or within 10 km of its destination; a destination without coordinates is never in
    it); anyone else sees no position. A suspect sample, or one older than 5 minutes, is never returned
    (last_update_age_seconds says how old the last one is). Decided on every read and answered with
    Cache-Control no-store: switching sharing off hides the position at once. A shipment you are not a
    party to is 404. The position is sensitive personal data: never store, log or forward it. First
    party only in v1: the position is returned only to Tubebe's own clients (the Workspace, Tubebe
    Driver and Tubebe's WhatsApp and Telegram channels); a third-party app, API key, connector or AI
    agent gets the same view (milestones, ETA window, freshness, session summary) with precision none,
    no position and position_withheld_reason third_party_client. Behind movement_live_tracking (404 as
    an unknown path while off).

    Args:
        shipment_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ShipmentTracking
    """

    return sync_detailed(
        shipment_id=shipment_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    shipment_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[ShipmentTracking]:
    """The shipment's live tracking as you may see it (every party; position only as the policy allows)

     Status, milestones, an arrival estimate (labelled an estimate), freshness, precision and, only when
    the policy allows it, the driver's latest plausible position. The carrier and the shipper see a
    precise position during an open, shared session; the consignee only in the approach window (an ETA
    within 30 minutes or within 10 km of its destination; a destination without coordinates is never in
    it); anyone else sees no position. A suspect sample, or one older than 5 minutes, is never returned
    (last_update_age_seconds says how old the last one is). Decided on every read and answered with
    Cache-Control no-store: switching sharing off hides the position at once. A shipment you are not a
    party to is 404. The position is sensitive personal data: never store, log or forward it. First
    party only in v1: the position is returned only to Tubebe's own clients (the Workspace, Tubebe
    Driver and Tubebe's WhatsApp and Telegram channels); a third-party app, API key, connector or AI
    agent gets the same view (milestones, ETA window, freshness, session summary) with precision none,
    no position and position_withheld_reason third_party_client. Behind movement_live_tracking (404 as
    an unknown path while off).

    Args:
        shipment_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ShipmentTracking]
    """

    kwargs = _get_kwargs(
        shipment_id=shipment_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shipment_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> ShipmentTracking | None:
    """The shipment's live tracking as you may see it (every party; position only as the policy allows)

     Status, milestones, an arrival estimate (labelled an estimate), freshness, precision and, only when
    the policy allows it, the driver's latest plausible position. The carrier and the shipper see a
    precise position during an open, shared session; the consignee only in the approach window (an ETA
    within 30 minutes or within 10 km of its destination; a destination without coordinates is never in
    it); anyone else sees no position. A suspect sample, or one older than 5 minutes, is never returned
    (last_update_age_seconds says how old the last one is). Decided on every read and answered with
    Cache-Control no-store: switching sharing off hides the position at once. A shipment you are not a
    party to is 404. The position is sensitive personal data: never store, log or forward it. First
    party only in v1: the position is returned only to Tubebe's own clients (the Workspace, Tubebe
    Driver and Tubebe's WhatsApp and Telegram channels); a third-party app, API key, connector or AI
    agent gets the same view (milestones, ETA window, freshness, session summary) with precision none,
    no position and position_withheld_reason third_party_client. Behind movement_live_tracking (404 as
    an unknown path while off).

    Args:
        shipment_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ShipmentTracking
    """

    return (
        await asyncio_detailed(
            shipment_id=shipment_id,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
