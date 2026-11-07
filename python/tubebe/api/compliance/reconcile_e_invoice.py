# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.e_invoice import EInvoice
from ...types import UNSET, Response, Unset


def _get_kwargs(
    e_invoice_id: str,
    *,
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
        "url": "/e-invoices/{e_invoice_id}/reconcile".format(
            e_invoice_id=quote(str(e_invoice_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EInvoice | None:
    if response.status_code == 202:
        response_202 = EInvoice.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EInvoice]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    e_invoice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EInvoice]:
    """Ask Tubebe to reconcile an e-invoice whose outcome is unknown now (no resend, no new number, no
    other route)

     Schedules an immediate reconciliation with the route's documented evidence (a status lookup where
    the route has one; otherwise Tubebe's reconciliation queue, where a person checks KRA and a second
    person approves). It never resends the document blind, never allocates a new invoice number and
    never changes the route. Only for state unknown (else 409 e_invoice_not_unknown); 403
    etims_not_enabled while eTIMS is off for you. Never billed.

    Args:
        e_invoice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EInvoice]
    """

    kwargs = _get_kwargs(
        e_invoice_id=e_invoice_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    e_invoice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EInvoice | None:
    """Ask Tubebe to reconcile an e-invoice whose outcome is unknown now (no resend, no new number, no
    other route)

     Schedules an immediate reconciliation with the route's documented evidence (a status lookup where
    the route has one; otherwise Tubebe's reconciliation queue, where a person checks KRA and a second
    person approves). It never resends the document blind, never allocates a new invoice number and
    never changes the route. Only for state unknown (else 409 e_invoice_not_unknown); 403
    etims_not_enabled while eTIMS is off for you. Never billed.

    Args:
        e_invoice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EInvoice
    """

    return sync_detailed(
        e_invoice_id=e_invoice_id,
        client=client,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    e_invoice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EInvoice]:
    """Ask Tubebe to reconcile an e-invoice whose outcome is unknown now (no resend, no new number, no
    other route)

     Schedules an immediate reconciliation with the route's documented evidence (a status lookup where
    the route has one; otherwise Tubebe's reconciliation queue, where a person checks KRA and a second
    person approves). It never resends the document blind, never allocates a new invoice number and
    never changes the route. Only for state unknown (else 409 e_invoice_not_unknown); 403
    etims_not_enabled while eTIMS is off for you. Never billed.

    Args:
        e_invoice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EInvoice]
    """

    kwargs = _get_kwargs(
        e_invoice_id=e_invoice_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    e_invoice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EInvoice | None:
    """Ask Tubebe to reconcile an e-invoice whose outcome is unknown now (no resend, no new number, no
    other route)

     Schedules an immediate reconciliation with the route's documented evidence (a status lookup where
    the route has one; otherwise Tubebe's reconciliation queue, where a person checks KRA and a second
    person approves). It never resends the document blind, never allocates a new invoice number and
    never changes the route. Only for state unknown (else 409 e_invoice_not_unknown); 403
    etims_not_enabled while eTIMS is off for you. Never billed.

    Args:
        e_invoice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EInvoice
    """

    return (
        await asyncio_detailed(
            e_invoice_id=e_invoice_id,
            client=client,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
