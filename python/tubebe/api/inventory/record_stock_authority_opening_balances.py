# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stock_authority_opening_balances import StockAuthorityOpeningBalances
from ...models.stock_authority_switch import StockAuthoritySwitch
from ...types import UNSET, Response, Unset


def _get_kwargs(
    switch_id: str,
    *,
    body: StockAuthorityOpeningBalances,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_connection, Unset):
        headers["Tubebe-Connection"] = tubebe_connection

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/stock-authority-switches/{switch_id}/opening-balances".format(
            switch_id=quote(str(switch_id), safe=""),
        ),
    }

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
    body: StockAuthorityOpeningBalances,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockAuthoritySwitch]:
    """Record opening balances for a switch in progress (up to 500 products per call)

     Every item the outlet tracks needs one (zero included) before the switch can be completed; a later
    balance for the same product replaces the earlier one. A switch to an external stock of record takes
    its opening balances from that system: send them with Tubebe-Connection naming its connection (409
    not_the_authority otherwise). A switch back to Tubebe takes your own full count. All or nothing: any
    invalid balance refuses the call (422; unknown_product, duplicate_product,
    must_be_the_product_base_unit). 409 invalid_state once the switch is completed or aborted. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthorityOpeningBalances): Opening balances for a switch in progress, one per
            product (a later one for the same product replaces it).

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
        tubebe_connection=tubebe_connection,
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
    body: StockAuthorityOpeningBalances,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockAuthoritySwitch | None:
    """Record opening balances for a switch in progress (up to 500 products per call)

     Every item the outlet tracks needs one (zero included) before the switch can be completed; a later
    balance for the same product replaces the earlier one. A switch to an external stock of record takes
    its opening balances from that system: send them with Tubebe-Connection naming its connection (409
    not_the_authority otherwise). A switch back to Tubebe takes your own full count. All or nothing: any
    invalid balance refuses the call (422; unknown_product, duplicate_product,
    must_be_the_product_base_unit). 409 invalid_state once the switch is completed or aborted. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthorityOpeningBalances): Opening balances for a switch in progress, one per
            product (a later one for the same product replaces it).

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
        tubebe_connection=tubebe_connection,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    switch_id: str,
    *,
    client: AuthenticatedClient,
    body: StockAuthorityOpeningBalances,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockAuthoritySwitch]:
    """Record opening balances for a switch in progress (up to 500 products per call)

     Every item the outlet tracks needs one (zero included) before the switch can be completed; a later
    balance for the same product replaces the earlier one. A switch to an external stock of record takes
    its opening balances from that system: send them with Tubebe-Connection naming its connection (409
    not_the_authority otherwise). A switch back to Tubebe takes your own full count. All or nothing: any
    invalid balance refuses the call (422; unknown_product, duplicate_product,
    must_be_the_product_base_unit). 409 invalid_state once the switch is completed or aborted. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthorityOpeningBalances): Opening balances for a switch in progress, one per
            product (a later one for the same product replaces it).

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
        tubebe_connection=tubebe_connection,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    switch_id: str,
    *,
    client: AuthenticatedClient,
    body: StockAuthorityOpeningBalances,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockAuthoritySwitch | None:
    """Record opening balances for a switch in progress (up to 500 products per call)

     Every item the outlet tracks needs one (zero included) before the switch can be completed; a later
    balance for the same product replaces the earlier one. A switch to an external stock of record takes
    its opening balances from that system: send them with Tubebe-Connection naming its connection (409
    not_the_authority otherwise). A switch back to Tubebe takes your own full count. All or nothing: any
    invalid balance refuses the call (422; unknown_product, duplicate_product,
    must_be_the_product_base_unit). 409 invalid_state once the switch is completed or aborted. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthorityOpeningBalances): Opening balances for a switch in progress, one per
            product (a later one for the same product replaces it).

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
            tubebe_connection=tubebe_connection,
            tubebe_version=tubebe_version,
        )
    ).parsed
