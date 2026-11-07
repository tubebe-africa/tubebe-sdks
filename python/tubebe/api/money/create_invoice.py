# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.invoice import Invoice
from ...models.invoice_create import InvoiceCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: InvoiceCreate,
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
        "url": "/invoices",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Invoice | None:
    if response.status_code == 201:
        response_201 = Invoice.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Invoice]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: InvoiceCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Invoice]:
    """Draft an invoice (emits invoice.created)

     Lines that name an order line (order_id with order_line_id) bill at most its invoiceable quantity in
    total across your invoices that are not void, drafts included, less issued credit notes (CI-35,
    DS-284): the delivered quantity, or the accepted quantity when the order's invoice_basis is
    accepted. Otherwise 422 exceeds_invoiceable_quantity, so split shipments are never billed twice.
    Lines without an order line (services, freight) are not counted.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InvoiceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Invoice]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: InvoiceCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Invoice | None:
    """Draft an invoice (emits invoice.created)

     Lines that name an order line (order_id with order_line_id) bill at most its invoiceable quantity in
    total across your invoices that are not void, drafts included, less issued credit notes (CI-35,
    DS-284): the delivered quantity, or the accepted quantity when the order's invoice_basis is
    accepted. Otherwise 422 exceeds_invoiceable_quantity, so split shipments are never billed twice.
    Lines without an order line (services, freight) are not counted.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InvoiceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Invoice
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: InvoiceCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Invoice]:
    """Draft an invoice (emits invoice.created)

     Lines that name an order line (order_id with order_line_id) bill at most its invoiceable quantity in
    total across your invoices that are not void, drafts included, less issued credit notes (CI-35,
    DS-284): the delivered quantity, or the accepted quantity when the order's invoice_basis is
    accepted. Otherwise 422 exceeds_invoiceable_quantity, so split shipments are never billed twice.
    Lines without an order line (services, freight) are not counted.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InvoiceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Invoice]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: InvoiceCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Invoice | None:
    """Draft an invoice (emits invoice.created)

     Lines that name an order line (order_id with order_line_id) bill at most its invoiceable quantity in
    total across your invoices that are not void, drafts included, less issued credit notes (CI-35,
    DS-284): the delivered quantity, or the accepted quantity when the order's invoice_basis is
    accepted. Otherwise 422 exceeds_invoiceable_quantity, so split shipments are never billed twice.
    Lines without an order line (services, freight) are not counted.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InvoiceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Invoice
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
