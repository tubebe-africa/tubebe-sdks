# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.e_invoice_kind import EInvoiceKind
from ...models.e_invoice_list import EInvoiceList
from ...models.e_invoice_state import EInvoiceState
from ...models.fiscal_route import FiscalRoute
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    invoice_id: str | Unset = UNSET,
    state: EInvoiceState | Unset = UNSET,
    kind: EInvoiceKind | Unset = UNSET,
    route: FiscalRoute | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["invoice_id"] = invoice_id

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state

    params["state"] = json_state

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind

    params["kind"] = json_kind

    json_route: str | Unset = UNSET
    if not isinstance(route, Unset):
        json_route = route

    params["route"] = json_route

    json_created_after: str | Unset = UNSET
    if not isinstance(created_after, Unset):
        json_created_after = created_after.isoformat()
    params["created_after"] = json_created_after

    json_created_before: str | Unset = UNSET
    if not isinstance(created_before, Unset):
        json_created_before = created_before.isoformat()
    params["created_before"] = json_created_before

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/e-invoices",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EInvoiceList | None:
    if response.status_code == 200:
        response_200 = EInvoiceList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EInvoiceList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    invoice_id: str | Unset = UNSET,
    state: EInvoiceState | Unset = UNSET,
    kind: EInvoiceKind | Unset = UNSET,
    route: FiscalRoute | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EInvoiceList]:
    """Fiscal documents (KRA eTIMS) of the invoices and credit notes you issued, or received once issued

     An e-invoice is the compliance record linked to one invoice or credit note, never a second invoice:
    invoices are created and issued through /invoices, and issuing creates the e-invoice when eTIMS is
    on for the seller. Only state accepted means validated by KRA. G2: the sandbox answers through
    simulated routes only (route_mode simulated, synthetic fiscal data); production has eTIMS off.

    Args:
        invoice_id (str | Unset):
        state (EInvoiceState | Unset): Fiscal state (G1 advisory D8). Clients must tolerate
            unknown values. Only `accepted` means validated by KRA.
            `not_submitted`: frozen and checked, waiting for its route (no invoice number yet).
            `queued`: numbered on its
            solution, waiting to be sent. `submitting`: sent (or being processed by the integrator),
            no answer yet.
            `unknown`: sent without a definitive answer (for example a timeout): Tubebe reconciles it
            with evidence before
            anything else and never sends it blind or through another route. `rejected`: KRA's
            definitive rejection.
            `correction_required`: the rejected invoice was voided; its correction is a new invoice.
        kind (EInvoiceKind | Unset):
        route (FiscalRoute | Unset): How the document reaches KRA. Never affects charges. `vscu`
            is reserved.
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EInvoiceList]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        state=state,
        kind=kind,
        route=route,
        created_after=created_after,
        created_before=created_before,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    invoice_id: str | Unset = UNSET,
    state: EInvoiceState | Unset = UNSET,
    kind: EInvoiceKind | Unset = UNSET,
    route: FiscalRoute | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EInvoiceList | None:
    """Fiscal documents (KRA eTIMS) of the invoices and credit notes you issued, or received once issued

     An e-invoice is the compliance record linked to one invoice or credit note, never a second invoice:
    invoices are created and issued through /invoices, and issuing creates the e-invoice when eTIMS is
    on for the seller. Only state accepted means validated by KRA. G2: the sandbox answers through
    simulated routes only (route_mode simulated, synthetic fiscal data); production has eTIMS off.

    Args:
        invoice_id (str | Unset):
        state (EInvoiceState | Unset): Fiscal state (G1 advisory D8). Clients must tolerate
            unknown values. Only `accepted` means validated by KRA.
            `not_submitted`: frozen and checked, waiting for its route (no invoice number yet).
            `queued`: numbered on its
            solution, waiting to be sent. `submitting`: sent (or being processed by the integrator),
            no answer yet.
            `unknown`: sent without a definitive answer (for example a timeout): Tubebe reconciles it
            with evidence before
            anything else and never sends it blind or through another route. `rejected`: KRA's
            definitive rejection.
            `correction_required`: the rejected invoice was voided; its correction is a new invoice.
        kind (EInvoiceKind | Unset):
        route (FiscalRoute | Unset): How the document reaches KRA. Never affects charges. `vscu`
            is reserved.
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EInvoiceList
    """

    return sync_detailed(
        client=client,
        invoice_id=invoice_id,
        state=state,
        kind=kind,
        route=route,
        created_after=created_after,
        created_before=created_before,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    invoice_id: str | Unset = UNSET,
    state: EInvoiceState | Unset = UNSET,
    kind: EInvoiceKind | Unset = UNSET,
    route: FiscalRoute | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EInvoiceList]:
    """Fiscal documents (KRA eTIMS) of the invoices and credit notes you issued, or received once issued

     An e-invoice is the compliance record linked to one invoice or credit note, never a second invoice:
    invoices are created and issued through /invoices, and issuing creates the e-invoice when eTIMS is
    on for the seller. Only state accepted means validated by KRA. G2: the sandbox answers through
    simulated routes only (route_mode simulated, synthetic fiscal data); production has eTIMS off.

    Args:
        invoice_id (str | Unset):
        state (EInvoiceState | Unset): Fiscal state (G1 advisory D8). Clients must tolerate
            unknown values. Only `accepted` means validated by KRA.
            `not_submitted`: frozen and checked, waiting for its route (no invoice number yet).
            `queued`: numbered on its
            solution, waiting to be sent. `submitting`: sent (or being processed by the integrator),
            no answer yet.
            `unknown`: sent without a definitive answer (for example a timeout): Tubebe reconciles it
            with evidence before
            anything else and never sends it blind or through another route. `rejected`: KRA's
            definitive rejection.
            `correction_required`: the rejected invoice was voided; its correction is a new invoice.
        kind (EInvoiceKind | Unset):
        route (FiscalRoute | Unset): How the document reaches KRA. Never affects charges. `vscu`
            is reserved.
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EInvoiceList]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        state=state,
        kind=kind,
        route=route,
        created_after=created_after,
        created_before=created_before,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    invoice_id: str | Unset = UNSET,
    state: EInvoiceState | Unset = UNSET,
    kind: EInvoiceKind | Unset = UNSET,
    route: FiscalRoute | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EInvoiceList | None:
    """Fiscal documents (KRA eTIMS) of the invoices and credit notes you issued, or received once issued

     An e-invoice is the compliance record linked to one invoice or credit note, never a second invoice:
    invoices are created and issued through /invoices, and issuing creates the e-invoice when eTIMS is
    on for the seller. Only state accepted means validated by KRA. G2: the sandbox answers through
    simulated routes only (route_mode simulated, synthetic fiscal data); production has eTIMS off.

    Args:
        invoice_id (str | Unset):
        state (EInvoiceState | Unset): Fiscal state (G1 advisory D8). Clients must tolerate
            unknown values. Only `accepted` means validated by KRA.
            `not_submitted`: frozen and checked, waiting for its route (no invoice number yet).
            `queued`: numbered on its
            solution, waiting to be sent. `submitting`: sent (or being processed by the integrator),
            no answer yet.
            `unknown`: sent without a definitive answer (for example a timeout): Tubebe reconciles it
            with evidence before
            anything else and never sends it blind or through another route. `rejected`: KRA's
            definitive rejection.
            `correction_required`: the rejected invoice was voided; its correction is a new invoice.
        kind (EInvoiceKind | Unset):
        route (FiscalRoute | Unset): How the document reaches KRA. Never affects charges. `vscu`
            is reserved.
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EInvoiceList
    """

    return (
        await asyncio_detailed(
            client=client,
            invoice_id=invoice_id,
            state=state,
            kind=kind,
            route=route,
            created_after=created_after,
            created_before=created_before,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
