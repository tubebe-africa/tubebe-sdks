# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stock_authority_switch import StockAuthoritySwitch
from ...models.stock_authority_switch_create import StockAuthoritySwitchCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    location_id: str,
    *,
    body: StockAuthoritySwitchCreate,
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
        "url": "/locations/{location_id}/stock-authority-switches".format(
            location_id=quote(str(location_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StockAuthoritySwitch | None:
    if response.status_code == 201:
        response_201 = StockAuthoritySwitch.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[StockAuthoritySwitch]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    location_id: str,
    *,
    client: AuthenticatedClient,
    body: StockAuthoritySwitchCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockAuthoritySwitch]:
    """Start switching an outlet's stock of record (to one external system, or back to Tubebe). Emits
    stock_authority_switch.requested

     The outlet's stock of record changes only through this procedure, never by an edit. To external:
    name an active connection of yours and the staleness threshold, expected sync interval and drift
    tolerance (no defaults); back to tubebe: none of them. The outlet goes to stock_of_record_status
    switching at once: stock writes and reservations there are refused (409 stock_authority_switching)
    until the switch is completed or aborted. Then record the opening balances (from the connection when
    switching to it) and complete it at or after effective_from. 409 switch_in_progress while another
    switch of the outlet is open; 409 already_the_stock_of_record when the outlet already has that mode
    (an external outlet moves to another connection by switching back to Tubebe first). 422
    unknown_connection or connection_not_active on connection_id. Only a person signed in to Tubebe ID
    who is an Admin of your organisation, with a step-up sign-in (403 person_required,
    role_not_permitted or step_up_required); never an API key, a machine client or an AI agent. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        location_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthoritySwitchCreate): To external: connection_id (an active connection of
            yours), staleness_threshold_minutes, expected_sync_interval_minutes and drift_tolerance
            are all required; there is no default. Back to tubebe: none of them is allowed. An outlet
            already external moves to another connection by switching back to Tubebe first.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockAuthoritySwitch]
    """

    kwargs = _get_kwargs(
        location_id=location_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    location_id: str,
    *,
    client: AuthenticatedClient,
    body: StockAuthoritySwitchCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockAuthoritySwitch | None:
    """Start switching an outlet's stock of record (to one external system, or back to Tubebe). Emits
    stock_authority_switch.requested

     The outlet's stock of record changes only through this procedure, never by an edit. To external:
    name an active connection of yours and the staleness threshold, expected sync interval and drift
    tolerance (no defaults); back to tubebe: none of them. The outlet goes to stock_of_record_status
    switching at once: stock writes and reservations there are refused (409 stock_authority_switching)
    until the switch is completed or aborted. Then record the opening balances (from the connection when
    switching to it) and complete it at or after effective_from. 409 switch_in_progress while another
    switch of the outlet is open; 409 already_the_stock_of_record when the outlet already has that mode
    (an external outlet moves to another connection by switching back to Tubebe first). 422
    unknown_connection or connection_not_active on connection_id. Only a person signed in to Tubebe ID
    who is an Admin of your organisation, with a step-up sign-in (403 person_required,
    role_not_permitted or step_up_required); never an API key, a machine client or an AI agent. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        location_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthoritySwitchCreate): To external: connection_id (an active connection of
            yours), staleness_threshold_minutes, expected_sync_interval_minutes and drift_tolerance
            are all required; there is no default. Back to tubebe: none of them is allowed. An outlet
            already external moves to another connection by switching back to Tubebe first.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockAuthoritySwitch
    """

    return sync_detailed(
        location_id=location_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    location_id: str,
    *,
    client: AuthenticatedClient,
    body: StockAuthoritySwitchCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockAuthoritySwitch]:
    """Start switching an outlet's stock of record (to one external system, or back to Tubebe). Emits
    stock_authority_switch.requested

     The outlet's stock of record changes only through this procedure, never by an edit. To external:
    name an active connection of yours and the staleness threshold, expected sync interval and drift
    tolerance (no defaults); back to tubebe: none of them. The outlet goes to stock_of_record_status
    switching at once: stock writes and reservations there are refused (409 stock_authority_switching)
    until the switch is completed or aborted. Then record the opening balances (from the connection when
    switching to it) and complete it at or after effective_from. 409 switch_in_progress while another
    switch of the outlet is open; 409 already_the_stock_of_record when the outlet already has that mode
    (an external outlet moves to another connection by switching back to Tubebe first). 422
    unknown_connection or connection_not_active on connection_id. Only a person signed in to Tubebe ID
    who is an Admin of your organisation, with a step-up sign-in (403 person_required,
    role_not_permitted or step_up_required); never an API key, a machine client or an AI agent. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        location_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthoritySwitchCreate): To external: connection_id (an active connection of
            yours), staleness_threshold_minutes, expected_sync_interval_minutes and drift_tolerance
            are all required; there is no default. Back to tubebe: none of them is allowed. An outlet
            already external moves to another connection by switching back to Tubebe first.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockAuthoritySwitch]
    """

    kwargs = _get_kwargs(
        location_id=location_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    location_id: str,
    *,
    client: AuthenticatedClient,
    body: StockAuthoritySwitchCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockAuthoritySwitch | None:
    """Start switching an outlet's stock of record (to one external system, or back to Tubebe). Emits
    stock_authority_switch.requested

     The outlet's stock of record changes only through this procedure, never by an edit. To external:
    name an active connection of yours and the staleness threshold, expected sync interval and drift
    tolerance (no defaults); back to tubebe: none of them. The outlet goes to stock_of_record_status
    switching at once: stock writes and reservations there are refused (409 stock_authority_switching)
    until the switch is completed or aborted. Then record the opening balances (from the connection when
    switching to it) and complete it at or after effective_from. 409 switch_in_progress while another
    switch of the outlet is open; 409 already_the_stock_of_record when the outlet already has that mode
    (an external outlet moves to another connection by switching back to Tubebe first). 422
    unknown_connection or connection_not_active on connection_id. Only a person signed in to Tubebe ID
    who is an Admin of your organisation, with a step-up sign-in (403 person_required,
    role_not_permitted or step_up_required); never an API key, a machine client or an AI agent. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        location_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthoritySwitchCreate): To external: connection_id (an active connection of
            yours), staleness_threshold_minutes, expected_sync_interval_minutes and drift_tolerance
            are all required; there is no default. Back to tubebe: none of them is allowed. An outlet
            already external moves to another connection by switching back to Tubebe first.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockAuthoritySwitch
    """

    return (
        await asyncio_detailed(
            location_id=location_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
