# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.fee_invoice_payment import FeeInvoicePayment
from ...models.fee_invoice_payment_create import FeeInvoicePaymentCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    invoice_id: str,
    *,
    body: FeeInvoicePaymentCreate,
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
        "url": "/billing/invoices/{invoice_id}/payments".format(
            invoice_id=quote(str(invoice_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> FeeInvoicePayment | None:
    if response.status_code == 201:
        response_201 = FeeInvoicePayment.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[FeeInvoicePayment]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    body: FeeInvoicePaymentCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[FeeInvoicePayment]:
    """Pay a Tubebe month-end invoice by M-Pesa or card (emits payment.requested; invoice.paid once
    verified)

     Starts the payment of one of your issued monthly Tubebe invoices (the invoice you see at GET
    /invoices, already fiscalised through eTIMS: in production your billing document's invoice, in the
    sandbox also a month-end fee invoice) into Tubebe's own revenue account: an M-Pesa prompt on
    Tubebe's Paybill to payer_phone, or a Paystack hosted checkout for payer_email, never a client-
    collection account. The amount is exactly what is open on the invoice. Follow it at GET
    /payments/{payment_id}; for a card, the checkout URL appears there once it is sent. The invoice is
    settled, and marked paid, only when Tubebe's own re-query verifies the payment: a provider callback
    alone never settles it. Errors: 403 mode_disabled while fee_invoice_collection_enabled, the payment
    initiation or the channel's revenue collection is off for your organisation (production: on for
    allowlisted pilot organisations only); 404 not_found when the invoice is not your Tubebe invoice;
    409 invalid_state when it is not issued, is in fiscal review or has nothing open; 409
    instruction_pending while a payment of it is in progress; 422 validation_failed
    (amount_not_whole_shillings: an amount with cents cannot be paid by M-Pesa, pay it by card).

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (FeeInvoicePaymentCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeeInvoicePayment]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    body: FeeInvoicePaymentCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> FeeInvoicePayment | None:
    """Pay a Tubebe month-end invoice by M-Pesa or card (emits payment.requested; invoice.paid once
    verified)

     Starts the payment of one of your issued monthly Tubebe invoices (the invoice you see at GET
    /invoices, already fiscalised through eTIMS: in production your billing document's invoice, in the
    sandbox also a month-end fee invoice) into Tubebe's own revenue account: an M-Pesa prompt on
    Tubebe's Paybill to payer_phone, or a Paystack hosted checkout for payer_email, never a client-
    collection account. The amount is exactly what is open on the invoice. Follow it at GET
    /payments/{payment_id}; for a card, the checkout URL appears there once it is sent. The invoice is
    settled, and marked paid, only when Tubebe's own re-query verifies the payment: a provider callback
    alone never settles it. Errors: 403 mode_disabled while fee_invoice_collection_enabled, the payment
    initiation or the channel's revenue collection is off for your organisation (production: on for
    allowlisted pilot organisations only); 404 not_found when the invoice is not your Tubebe invoice;
    409 invalid_state when it is not issued, is in fiscal review or has nothing open; 409
    instruction_pending while a payment of it is in progress; 422 validation_failed
    (amount_not_whole_shillings: an amount with cents cannot be paid by M-Pesa, pay it by card).

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (FeeInvoicePaymentCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeeInvoicePayment
    """

    return sync_detailed(
        invoice_id=invoice_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    body: FeeInvoicePaymentCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[FeeInvoicePayment]:
    """Pay a Tubebe month-end invoice by M-Pesa or card (emits payment.requested; invoice.paid once
    verified)

     Starts the payment of one of your issued monthly Tubebe invoices (the invoice you see at GET
    /invoices, already fiscalised through eTIMS: in production your billing document's invoice, in the
    sandbox also a month-end fee invoice) into Tubebe's own revenue account: an M-Pesa prompt on
    Tubebe's Paybill to payer_phone, or a Paystack hosted checkout for payer_email, never a client-
    collection account. The amount is exactly what is open on the invoice. Follow it at GET
    /payments/{payment_id}; for a card, the checkout URL appears there once it is sent. The invoice is
    settled, and marked paid, only when Tubebe's own re-query verifies the payment: a provider callback
    alone never settles it. Errors: 403 mode_disabled while fee_invoice_collection_enabled, the payment
    initiation or the channel's revenue collection is off for your organisation (production: on for
    allowlisted pilot organisations only); 404 not_found when the invoice is not your Tubebe invoice;
    409 invalid_state when it is not issued, is in fiscal review or has nothing open; 409
    instruction_pending while a payment of it is in progress; 422 validation_failed
    (amount_not_whole_shillings: an amount with cents cannot be paid by M-Pesa, pay it by card).

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (FeeInvoicePaymentCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FeeInvoicePayment]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    body: FeeInvoicePaymentCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> FeeInvoicePayment | None:
    """Pay a Tubebe month-end invoice by M-Pesa or card (emits payment.requested; invoice.paid once
    verified)

     Starts the payment of one of your issued monthly Tubebe invoices (the invoice you see at GET
    /invoices, already fiscalised through eTIMS: in production your billing document's invoice, in the
    sandbox also a month-end fee invoice) into Tubebe's own revenue account: an M-Pesa prompt on
    Tubebe's Paybill to payer_phone, or a Paystack hosted checkout for payer_email, never a client-
    collection account. The amount is exactly what is open on the invoice. Follow it at GET
    /payments/{payment_id}; for a card, the checkout URL appears there once it is sent. The invoice is
    settled, and marked paid, only when Tubebe's own re-query verifies the payment: a provider callback
    alone never settles it. Errors: 403 mode_disabled while fee_invoice_collection_enabled, the payment
    initiation or the channel's revenue collection is off for your organisation (production: on for
    allowlisted pilot organisations only); 404 not_found when the invoice is not your Tubebe invoice;
    409 invalid_state when it is not issued, is in fiscal review or has nothing open; 409
    instruction_pending while a payment of it is in progress; 422 validation_failed
    (amount_not_whole_shillings: an amount with cents cannot be paid by M-Pesa, pay it by card).

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (FeeInvoicePaymentCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FeeInvoicePayment
    """

    return (
        await asyncio_detailed(
            invoice_id=invoice_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
