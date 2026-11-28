# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.location_sample_batch import LocationSampleBatch
from ...models.location_sample_batch_create import LocationSampleBatchCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shipment_id: str,
    *,
    body: LocationSampleBatchCreate,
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
        "url": "/shipments/{shipment_id}/location-samples".format(
            shipment_id=quote(str(shipment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> LocationSampleBatch | None:
    if response.status_code == 200:
        response_200 = LocationSampleBatch.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[LocationSampleBatch]:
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
    body: LocationSampleBatchCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[LocationSampleBatch]:
    """Send up to 50 location samples into the open session (the assigned driver)

     By the shipment's assigned driver (anyone else gets 403 `not_permitted`), into its open session (409
    `tracking_no_session` without one, or after it ended). Each sample is accepted, accepted but marked
    suspect (an implied speed above 200 km/h from the last plausible sample; never shown), or rejected
    with a reason: before the session started, more than 2 minutes ahead of Tubebe's clock, accuracy
    worse than 1,000 m, or less than 10 seconds after the previous accepted sample. Positions are
    sensitive personal data: sealed at rest, never in an event, a log line or a URL, deleted 24 hours
    after the session ends. A retry with the same Idempotency-Key replays the answer. Tubebe Driver only
    in v1: any other client (a third-party app, API key, connector, AI agent, or Tubebe's own chat
    channels) gets 403 `tracking_first_party_only`; later phases may certify carrier TMS and GPS
    integrations through Connect. Behind movement_live_tracking (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (LocationSampleBatchCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LocationSampleBatch]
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
    body: LocationSampleBatchCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> LocationSampleBatch | None:
    """Send up to 50 location samples into the open session (the assigned driver)

     By the shipment's assigned driver (anyone else gets 403 `not_permitted`), into its open session (409
    `tracking_no_session` without one, or after it ended). Each sample is accepted, accepted but marked
    suspect (an implied speed above 200 km/h from the last plausible sample; never shown), or rejected
    with a reason: before the session started, more than 2 minutes ahead of Tubebe's clock, accuracy
    worse than 1,000 m, or less than 10 seconds after the previous accepted sample. Positions are
    sensitive personal data: sealed at rest, never in an event, a log line or a URL, deleted 24 hours
    after the session ends. A retry with the same Idempotency-Key replays the answer. Tubebe Driver only
    in v1: any other client (a third-party app, API key, connector, AI agent, or Tubebe's own chat
    channels) gets 403 `tracking_first_party_only`; later phases may certify carrier TMS and GPS
    integrations through Connect. Behind movement_live_tracking (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (LocationSampleBatchCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LocationSampleBatch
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
    body: LocationSampleBatchCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[LocationSampleBatch]:
    """Send up to 50 location samples into the open session (the assigned driver)

     By the shipment's assigned driver (anyone else gets 403 `not_permitted`), into its open session (409
    `tracking_no_session` without one, or after it ended). Each sample is accepted, accepted but marked
    suspect (an implied speed above 200 km/h from the last plausible sample; never shown), or rejected
    with a reason: before the session started, more than 2 minutes ahead of Tubebe's clock, accuracy
    worse than 1,000 m, or less than 10 seconds after the previous accepted sample. Positions are
    sensitive personal data: sealed at rest, never in an event, a log line or a URL, deleted 24 hours
    after the session ends. A retry with the same Idempotency-Key replays the answer. Tubebe Driver only
    in v1: any other client (a third-party app, API key, connector, AI agent, or Tubebe's own chat
    channels) gets 403 `tracking_first_party_only`; later phases may certify carrier TMS and GPS
    integrations through Connect. Behind movement_live_tracking (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (LocationSampleBatchCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LocationSampleBatch]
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
    body: LocationSampleBatchCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> LocationSampleBatch | None:
    """Send up to 50 location samples into the open session (the assigned driver)

     By the shipment's assigned driver (anyone else gets 403 `not_permitted`), into its open session (409
    `tracking_no_session` without one, or after it ended). Each sample is accepted, accepted but marked
    suspect (an implied speed above 200 km/h from the last plausible sample; never shown), or rejected
    with a reason: before the session started, more than 2 minutes ahead of Tubebe's clock, accuracy
    worse than 1,000 m, or less than 10 seconds after the previous accepted sample. Positions are
    sensitive personal data: sealed at rest, never in an event, a log line or a URL, deleted 24 hours
    after the session ends. A retry with the same Idempotency-Key replays the answer. Tubebe Driver only
    in v1: any other client (a third-party app, API key, connector, AI agent, or Tubebe's own chat
    channels) gets 403 `tracking_first_party_only`; later phases may certify carrier TMS and GPS
    integrations through Connect. Behind movement_live_tracking (404 as an unknown path while off).

    Args:
        shipment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (LocationSampleBatchCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LocationSampleBatch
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
