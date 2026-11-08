# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.complete_stock_authority_switch_body import (
    CompleteStockAuthoritySwitchBody,
)
from ...models.stock_authority_switch import StockAuthoritySwitch
from ...types import UNSET, Response, Unset


def _get_kwargs(
    switch_id: str,
    *,
    body: CompleteStockAuthoritySwitchBody | Unset = UNSET,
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
        "url": "/stock-authority-switches/{switch_id}/complete".format(
            switch_id=quote(str(switch_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StockAuthoritySwitch | None:
    if response.status_code == 200:
        response_200 = StockAuthoritySwitch.from_dict(response.json())

        return response_200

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
    switch_id: str,
    *,
    client: AuthenticatedClient,
    body: CompleteStockAuthoritySwitchBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockAuthoritySwitch]:
    """Complete a switch; the outlet's new stock of record takes effect. Emits
    stock_authority_switch.completed and location.updated

     At or after effective_from (409 not_yet_effective) and once every item of the outlet has an opening
    balance (409 opening_balances_incomplete). The opening balances become the ledger as opening counts
    (reason opening, source system): an item whose balance differs from the previous ledger raises the
    inventory exception switch_opening_variance. When authority leaves Tubebe, the outlet's open
    reservations are released (listed in released_reservations): the external system allocates from then
    on. 409 invalid_state once completed or aborted. Only a person signed in to Tubebe ID who is an
    Admin of your organisation, with a step-up sign-in (403 person_required, role_not_permitted or
    step_up_required); never an API key, a machine client or an AI agent. While connector_kit_enabled is
    off for your organisation (sandbox on, production off) this operation answers 404 exactly as an
    unknown path (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CompleteStockAuthoritySwitchBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockAuthoritySwitch]
    """

    kwargs = _get_kwargs(
        switch_id=switch_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    switch_id: str,
    *,
    client: AuthenticatedClient,
    body: CompleteStockAuthoritySwitchBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockAuthoritySwitch | None:
    """Complete a switch; the outlet's new stock of record takes effect. Emits
    stock_authority_switch.completed and location.updated

     At or after effective_from (409 not_yet_effective) and once every item of the outlet has an opening
    balance (409 opening_balances_incomplete). The opening balances become the ledger as opening counts
    (reason opening, source system): an item whose balance differs from the previous ledger raises the
    inventory exception switch_opening_variance. When authority leaves Tubebe, the outlet's open
    reservations are released (listed in released_reservations): the external system allocates from then
    on. 409 invalid_state once completed or aborted. Only a person signed in to Tubebe ID who is an
    Admin of your organisation, with a step-up sign-in (403 person_required, role_not_permitted or
    step_up_required); never an API key, a machine client or an AI agent. While connector_kit_enabled is
    off for your organisation (sandbox on, production off) this operation answers 404 exactly as an
    unknown path (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CompleteStockAuthoritySwitchBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockAuthoritySwitch
    """

    return sync_detailed(
        switch_id=switch_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    switch_id: str,
    *,
    client: AuthenticatedClient,
    body: CompleteStockAuthoritySwitchBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockAuthoritySwitch]:
    """Complete a switch; the outlet's new stock of record takes effect. Emits
    stock_authority_switch.completed and location.updated

     At or after effective_from (409 not_yet_effective) and once every item of the outlet has an opening
    balance (409 opening_balances_incomplete). The opening balances become the ledger as opening counts
    (reason opening, source system): an item whose balance differs from the previous ledger raises the
    inventory exception switch_opening_variance. When authority leaves Tubebe, the outlet's open
    reservations are released (listed in released_reservations): the external system allocates from then
    on. 409 invalid_state once completed or aborted. Only a person signed in to Tubebe ID who is an
    Admin of your organisation, with a step-up sign-in (403 person_required, role_not_permitted or
    step_up_required); never an API key, a machine client or an AI agent. While connector_kit_enabled is
    off for your organisation (sandbox on, production off) this operation answers 404 exactly as an
    unknown path (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CompleteStockAuthoritySwitchBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockAuthoritySwitch]
    """

    kwargs = _get_kwargs(
        switch_id=switch_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    switch_id: str,
    *,
    client: AuthenticatedClient,
    body: CompleteStockAuthoritySwitchBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockAuthoritySwitch | None:
    """Complete a switch; the outlet's new stock of record takes effect. Emits
    stock_authority_switch.completed and location.updated

     At or after effective_from (409 not_yet_effective) and once every item of the outlet has an opening
    balance (409 opening_balances_incomplete). The opening balances become the ledger as opening counts
    (reason opening, source system): an item whose balance differs from the previous ledger raises the
    inventory exception switch_opening_variance. When authority leaves Tubebe, the outlet's open
    reservations are released (listed in released_reservations): the external system allocates from then
    on. 409 invalid_state once completed or aborted. Only a person signed in to Tubebe ID who is an
    Admin of your organisation, with a step-up sign-in (403 person_required, role_not_permitted or
    step_up_required); never an API key, a machine client or an AI agent. While connector_kit_enabled is
    off for your organisation (sandbox on, production off) this operation answers 404 exactly as an
    unknown path (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CompleteStockAuthoritySwitchBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockAuthoritySwitch
    """

    return (
        await asyncio_detailed(
            switch_id=switch_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
