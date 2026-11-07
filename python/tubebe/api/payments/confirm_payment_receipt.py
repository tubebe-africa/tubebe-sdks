# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.payment import Payment
from ...models.receipt_confirmation import ReceiptConfirmation
from ...types import UNSET, Response, Unset


def _get_kwargs(
    payment_id: str,
    *,
    body: ReceiptConfirmation,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_approval, Unset):
        headers["Tubebe-Approval"] = tubebe_approval

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/payments/{payment_id}/confirm-receipt".format(
            payment_id=quote(str(payment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Payment | None:
    if response.status_code == 200:
        response_200 = Payment.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Payment]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    payment_id: str,
    *,
    client: AuthenticatedClient,
    body: ReceiptConfirmation,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Payment]:
    """Supplier acknowledges money received directly (merchant-direct; tier supplier_confirmed; emits
    payment.supplier_confirmed)

     Merchant-direct only, while merchant_direct or external_payment_enabled is on for the organisation
    (both off in production). The payment keeps its state with tier supplier_confirmed, labelled "Marked
    paid by the supplier (not verified by Tubebe)"; the invoice becomes supplier_acknowledged, never
    paid, and nothing about the trade, its completion or its value changes. AI agent credentials may not
    call it; an approval is needed when the approval policy asks for one. Errors: 403 mode_disabled
    while payments_core_enabled is off (production: off). 403 mode_disabled, 403 not_permitted (not the
    supplier), 404 not_found, 409 not_merchant_direct, 409 evidence_duplicate, 409 invalid_state, 412
    precondition_failed, 422 intent_amount_mismatch, 422 payment_destination_unverified, 422
    validation_failed.

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ReceiptConfirmation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Payment]
    """

    kwargs = _get_kwargs(
        payment_id=payment_id,
        body=body,
        tubebe_approval=tubebe_approval,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    payment_id: str,
    *,
    client: AuthenticatedClient,
    body: ReceiptConfirmation,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Payment | None:
    """Supplier acknowledges money received directly (merchant-direct; tier supplier_confirmed; emits
    payment.supplier_confirmed)

     Merchant-direct only, while merchant_direct or external_payment_enabled is on for the organisation
    (both off in production). The payment keeps its state with tier supplier_confirmed, labelled "Marked
    paid by the supplier (not verified by Tubebe)"; the invoice becomes supplier_acknowledged, never
    paid, and nothing about the trade, its completion or its value changes. AI agent credentials may not
    call it; an approval is needed when the approval policy asks for one. Errors: 403 mode_disabled
    while payments_core_enabled is off (production: off). 403 mode_disabled, 403 not_permitted (not the
    supplier), 404 not_found, 409 not_merchant_direct, 409 evidence_duplicate, 409 invalid_state, 412
    precondition_failed, 422 intent_amount_mismatch, 422 payment_destination_unverified, 422
    validation_failed.

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ReceiptConfirmation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Payment
    """

    return sync_detailed(
        payment_id=payment_id,
        client=client,
        body=body,
        tubebe_approval=tubebe_approval,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    payment_id: str,
    *,
    client: AuthenticatedClient,
    body: ReceiptConfirmation,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Payment]:
    """Supplier acknowledges money received directly (merchant-direct; tier supplier_confirmed; emits
    payment.supplier_confirmed)

     Merchant-direct only, while merchant_direct or external_payment_enabled is on for the organisation
    (both off in production). The payment keeps its state with tier supplier_confirmed, labelled "Marked
    paid by the supplier (not verified by Tubebe)"; the invoice becomes supplier_acknowledged, never
    paid, and nothing about the trade, its completion or its value changes. AI agent credentials may not
    call it; an approval is needed when the approval policy asks for one. Errors: 403 mode_disabled
    while payments_core_enabled is off (production: off). 403 mode_disabled, 403 not_permitted (not the
    supplier), 404 not_found, 409 not_merchant_direct, 409 evidence_duplicate, 409 invalid_state, 412
    precondition_failed, 422 intent_amount_mismatch, 422 payment_destination_unverified, 422
    validation_failed.

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ReceiptConfirmation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Payment]
    """

    kwargs = _get_kwargs(
        payment_id=payment_id,
        body=body,
        tubebe_approval=tubebe_approval,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    payment_id: str,
    *,
    client: AuthenticatedClient,
    body: ReceiptConfirmation,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Payment | None:
    """Supplier acknowledges money received directly (merchant-direct; tier supplier_confirmed; emits
    payment.supplier_confirmed)

     Merchant-direct only, while merchant_direct or external_payment_enabled is on for the organisation
    (both off in production). The payment keeps its state with tier supplier_confirmed, labelled "Marked
    paid by the supplier (not verified by Tubebe)"; the invoice becomes supplier_acknowledged, never
    paid, and nothing about the trade, its completion or its value changes. AI agent credentials may not
    call it; an approval is needed when the approval policy asks for one. Errors: 403 mode_disabled
    while payments_core_enabled is off (production: off). 403 mode_disabled, 403 not_permitted (not the
    supplier), 404 not_found, 409 not_merchant_direct, 409 evidence_duplicate, 409 invalid_state, 412
    precondition_failed, 422 intent_amount_mismatch, 422 payment_destination_unverified, 422
    validation_failed.

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ReceiptConfirmation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Payment
    """

    return (
        await asyncio_detailed(
            payment_id=payment_id,
            client=client,
            body=body,
            tubebe_approval=tubebe_approval,
            idempotency_key=idempotency_key,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
