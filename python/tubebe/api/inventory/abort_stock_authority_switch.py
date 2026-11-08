# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stock_authority_switch import StockAuthoritySwitch
from ...models.stock_authority_switch_abort import StockAuthoritySwitchAbort
from ...types import UNSET, Response, Unset


def _get_kwargs(
    switch_id: str,
    *,
    body: StockAuthoritySwitchAbort,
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
        "url": "/stock-authority-switches/{switch_id}/abort".format(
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
    body: StockAuthoritySwitchAbort,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockAuthoritySwitch]:
    """Abort a switch in progress; the outlet keeps its previous stock of record. Emits
    stock_authority_switch.aborted

     The opening balances recorded so far are kept with the switch and never applied. 409 invalid_state
    once completed or aborted. Only a person signed in to Tubebe ID who is an Admin of your
    organisation, with a step-up sign-in (403 person_required, role_not_permitted or step_up_required);
    never an API key, a machine client or an AI agent. While connector_kit_enabled is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthoritySwitchAbort):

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
    body: StockAuthoritySwitchAbort,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockAuthoritySwitch | None:
    """Abort a switch in progress; the outlet keeps its previous stock of record. Emits
    stock_authority_switch.aborted

     The opening balances recorded so far are kept with the switch and never applied. 409 invalid_state
    once completed or aborted. Only a person signed in to Tubebe ID who is an Admin of your
    organisation, with a step-up sign-in (403 person_required, role_not_permitted or step_up_required);
    never an API key, a machine client or an AI agent. While connector_kit_enabled is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthoritySwitchAbort):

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
    body: StockAuthoritySwitchAbort,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockAuthoritySwitch]:
    """Abort a switch in progress; the outlet keeps its previous stock of record. Emits
    stock_authority_switch.aborted

     The opening balances recorded so far are kept with the switch and never applied. 409 invalid_state
    once completed or aborted. Only a person signed in to Tubebe ID who is an Admin of your
    organisation, with a step-up sign-in (403 person_required, role_not_permitted or step_up_required);
    never an API key, a machine client or an AI agent. While connector_kit_enabled is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthoritySwitchAbort):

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
    body: StockAuthoritySwitchAbort,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockAuthoritySwitch | None:
    """Abort a switch in progress; the outlet keeps its previous stock of record. Emits
    stock_authority_switch.aborted

     The opening balances recorded so far are kept with the switch and never applied. 409 invalid_state
    once completed or aborted. Only a person signed in to Tubebe ID who is an Admin of your
    organisation, with a step-up sign-in (403 person_required, role_not_permitted or step_up_required);
    never an API key, a machine client or an AI agent. While connector_kit_enabled is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        switch_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (StockAuthoritySwitchAbort):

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
