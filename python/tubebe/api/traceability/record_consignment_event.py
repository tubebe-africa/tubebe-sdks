# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.consignment import Consignment
from ...models.consignment_event_create import ConsignmentEventCreate
from ...models.trace_event import TraceEvent
from ...types import UNSET, Response, Unset


def _get_kwargs(
    consignment_id: str,
    *,
    body: ConsignmentEventCreate,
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
        "url": "/consignments/{consignment_id}/events".format(
            consignment_id=quote(str(consignment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Consignment | TraceEvent | None:
    if response.status_code == 201:

        def _parse_response_201(data: object) -> Consignment | TraceEvent:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_consignment_event_result_type_0 = (
                    Consignment.from_dict(data)
                )

                return componentsschemas_consignment_event_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_consignment_event_result_type_1 = TraceEvent.from_dict(
                data
            )

            return componentsschemas_consignment_event_result_type_1

        response_201 = _parse_response_201(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Consignment | TraceEvent]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    consignment_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsignmentEventCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Consignment | TraceEvent]:
    """Record a port, airline or buyer step (departing, arriving, receiving move the consignment)

    Args:
        consignment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentEventCreate): A port, airline or buyer step. departing moves a ready
            consignment in transit, arriving to arrived, receiving (the buyer's receipt) closes it.
            Without lots, the event is about every lot on the consignment. While
            trace_onward_legs_enabled is on (ADR-EXP-02), a closed consignment takes onward events
            (the importer's onward shipping, a distribution centre's or store's receiving, storing,
            stocking: on shelf), which change no status and are shown to the owner only; shipping,
            stocking, sellable_not_accessible and the custodians importer, distributor and retailer
            are accepted only then (422 unknown_value while the flag is off, 409 invalid_state before
            the receipt).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Consignment | TraceEvent]
    """

    kwargs = _get_kwargs(
        consignment_id=consignment_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    consignment_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsignmentEventCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Consignment | TraceEvent | None:
    """Record a port, airline or buyer step (departing, arriving, receiving move the consignment)

    Args:
        consignment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentEventCreate): A port, airline or buyer step. departing moves a ready
            consignment in transit, arriving to arrived, receiving (the buyer's receipt) closes it.
            Without lots, the event is about every lot on the consignment. While
            trace_onward_legs_enabled is on (ADR-EXP-02), a closed consignment takes onward events
            (the importer's onward shipping, a distribution centre's or store's receiving, storing,
            stocking: on shelf), which change no status and are shown to the owner only; shipping,
            stocking, sellable_not_accessible and the custodians importer, distributor and retailer
            are accepted only then (422 unknown_value while the flag is off, 409 invalid_state before
            the receipt).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Consignment | TraceEvent
    """

    return sync_detailed(
        consignment_id=consignment_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    consignment_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsignmentEventCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Consignment | TraceEvent]:
    """Record a port, airline or buyer step (departing, arriving, receiving move the consignment)

    Args:
        consignment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentEventCreate): A port, airline or buyer step. departing moves a ready
            consignment in transit, arriving to arrived, receiving (the buyer's receipt) closes it.
            Without lots, the event is about every lot on the consignment. While
            trace_onward_legs_enabled is on (ADR-EXP-02), a closed consignment takes onward events
            (the importer's onward shipping, a distribution centre's or store's receiving, storing,
            stocking: on shelf), which change no status and are shown to the owner only; shipping,
            stocking, sellable_not_accessible and the custodians importer, distributor and retailer
            are accepted only then (422 unknown_value while the flag is off, 409 invalid_state before
            the receipt).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Consignment | TraceEvent]
    """

    kwargs = _get_kwargs(
        consignment_id=consignment_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    consignment_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsignmentEventCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Consignment | TraceEvent | None:
    """Record a port, airline or buyer step (departing, arriving, receiving move the consignment)

    Args:
        consignment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentEventCreate): A port, airline or buyer step. departing moves a ready
            consignment in transit, arriving to arrived, receiving (the buyer's receipt) closes it.
            Without lots, the event is about every lot on the consignment. While
            trace_onward_legs_enabled is on (ADR-EXP-02), a closed consignment takes onward events
            (the importer's onward shipping, a distribution centre's or store's receiving, storing,
            stocking: on shelf), which change no status and are shown to the owner only; shipping,
            stocking, sellable_not_accessible and the custodians importer, distributor and retailer
            are accepted only then (422 unknown_value while the flag is off, 409 invalid_state before
            the receipt).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Consignment | TraceEvent
    """

    return (
        await asyncio_detailed(
            consignment_id=consignment_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
