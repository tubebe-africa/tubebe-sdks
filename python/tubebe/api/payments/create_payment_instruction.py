# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.payment_instruction import PaymentInstruction
from ...models.payment_instruction_create import PaymentInstructionCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    payment_id: str,
    *,
    body: PaymentInstructionCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_approval, Unset):
        headers["Tubebe-Approval"] = tubebe_approval

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/payments/{payment_id}/instructions".format(
            payment_id=quote(str(payment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PaymentInstruction | None:
    if response.status_code == 201:
        response_201 = PaymentInstruction.from_dict(response.json())

        return response_201

    if response.status_code == 202:
        response_202 = PaymentInstruction.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PaymentInstruction]:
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
    body: PaymentInstructionCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentInstruction]:
    """Get how to pay - Paybill and reference, a bank reference, cash on delivery, or start an M-Pesa
    prompt or card checkout (emits payment.instruction_issued)

     Moves the payment to awaiting_payment. An instruction is never evidence of payment. Class A3 with a
    mandatory human approval (Tubebe-Approval); AI agent credentials may not call it. mpesa_stk and
    card_checkout are asynchronous (DS-173; ADR-RAIL-09): the payer (the buyer) sends only the contact
    the method needs (payer_phone for mpesa_stk, payer_email for card_checkout; the other is refused);
    the request commits the queued instruction, the sealed contact and the provider attempt together and
    answers 202; a worker sends the attempt once, and payment.initiation shows how far it got (GET
    /payments/{payment_id}). The approval never carries the contact: request it without payer_phone or
    payer_email (422 personal_data_not_allowed otherwise); the call is compared with it without them. A
    NEW ATTEMPT (DS-174 E-1; automatic re-initiation stays disabled): on a payment that already had an
    mpesa_stk or card_checkout attempt, the payer may start another one only when the provider's own
    answer confirmed the latest attempt final and unpaid (payment.initiation.terminal,
    new_attempt_allowed: Tubebe's STK Query or Paystack Verify, or the provider refusing the request;
    local expiry or an unknown outcome never does), nothing was received, and the request is a fresh
    instruction: an Idempotency-Key never used for this payment. The new attempt gets its own number
    (attempt_no), reference and sealed contact, and the payment returns to awaiting_payment. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 403 mode_disabled (channel not
    enabled: payment_initiation_enabled off - production - or the contact keys or a collection account
    not configured), 403 payer_only (the supplier starting a prompt or checkout), 403 approval_required,
    404 not_found, 409 instruction_pending (an instruction is already open; never sent twice), 409
    invalid_state, 409 previous_attempt_not_terminal (the latest attempt is not confirmed final by the
    provider), 409 new_attempt_not_allowed (money was reported, the payment is closed, under a money
    review or expired), 409 instruction_not_fresh (the Idempotency-Key was already used for an attempt
    of this payment), 409 attempt_limit_reached (attempt 9 was the last), 422
    payment_destination_unverified (merchant-direct without a verified destination version), 422
    validation_failed (including not_for_this_payment: a prompt or checkout for a payment that is not
    controlled collection; amount_not_whole_shillings: an M-Pesa prompt for cents).

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentInstructionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentInstruction]
    """

    kwargs = _get_kwargs(
        payment_id=payment_id,
        body=body,
        tubebe_approval=tubebe_approval,
        idempotency_key=idempotency_key,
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
    body: PaymentInstructionCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentInstruction | None:
    """Get how to pay - Paybill and reference, a bank reference, cash on delivery, or start an M-Pesa
    prompt or card checkout (emits payment.instruction_issued)

     Moves the payment to awaiting_payment. An instruction is never evidence of payment. Class A3 with a
    mandatory human approval (Tubebe-Approval); AI agent credentials may not call it. mpesa_stk and
    card_checkout are asynchronous (DS-173; ADR-RAIL-09): the payer (the buyer) sends only the contact
    the method needs (payer_phone for mpesa_stk, payer_email for card_checkout; the other is refused);
    the request commits the queued instruction, the sealed contact and the provider attempt together and
    answers 202; a worker sends the attempt once, and payment.initiation shows how far it got (GET
    /payments/{payment_id}). The approval never carries the contact: request it without payer_phone or
    payer_email (422 personal_data_not_allowed otherwise); the call is compared with it without them. A
    NEW ATTEMPT (DS-174 E-1; automatic re-initiation stays disabled): on a payment that already had an
    mpesa_stk or card_checkout attempt, the payer may start another one only when the provider's own
    answer confirmed the latest attempt final and unpaid (payment.initiation.terminal,
    new_attempt_allowed: Tubebe's STK Query or Paystack Verify, or the provider refusing the request;
    local expiry or an unknown outcome never does), nothing was received, and the request is a fresh
    instruction: an Idempotency-Key never used for this payment. The new attempt gets its own number
    (attempt_no), reference and sealed contact, and the payment returns to awaiting_payment. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 403 mode_disabled (channel not
    enabled: payment_initiation_enabled off - production - or the contact keys or a collection account
    not configured), 403 payer_only (the supplier starting a prompt or checkout), 403 approval_required,
    404 not_found, 409 instruction_pending (an instruction is already open; never sent twice), 409
    invalid_state, 409 previous_attempt_not_terminal (the latest attempt is not confirmed final by the
    provider), 409 new_attempt_not_allowed (money was reported, the payment is closed, under a money
    review or expired), 409 instruction_not_fresh (the Idempotency-Key was already used for an attempt
    of this payment), 409 attempt_limit_reached (attempt 9 was the last), 422
    payment_destination_unverified (merchant-direct without a verified destination version), 422
    validation_failed (including not_for_this_payment: a prompt or checkout for a payment that is not
    controlled collection; amount_not_whole_shillings: an M-Pesa prompt for cents).

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentInstructionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentInstruction
    """

    return sync_detailed(
        payment_id=payment_id,
        client=client,
        body=body,
        tubebe_approval=tubebe_approval,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    payment_id: str,
    *,
    client: AuthenticatedClient,
    body: PaymentInstructionCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentInstruction]:
    """Get how to pay - Paybill and reference, a bank reference, cash on delivery, or start an M-Pesa
    prompt or card checkout (emits payment.instruction_issued)

     Moves the payment to awaiting_payment. An instruction is never evidence of payment. Class A3 with a
    mandatory human approval (Tubebe-Approval); AI agent credentials may not call it. mpesa_stk and
    card_checkout are asynchronous (DS-173; ADR-RAIL-09): the payer (the buyer) sends only the contact
    the method needs (payer_phone for mpesa_stk, payer_email for card_checkout; the other is refused);
    the request commits the queued instruction, the sealed contact and the provider attempt together and
    answers 202; a worker sends the attempt once, and payment.initiation shows how far it got (GET
    /payments/{payment_id}). The approval never carries the contact: request it without payer_phone or
    payer_email (422 personal_data_not_allowed otherwise); the call is compared with it without them. A
    NEW ATTEMPT (DS-174 E-1; automatic re-initiation stays disabled): on a payment that already had an
    mpesa_stk or card_checkout attempt, the payer may start another one only when the provider's own
    answer confirmed the latest attempt final and unpaid (payment.initiation.terminal,
    new_attempt_allowed: Tubebe's STK Query or Paystack Verify, or the provider refusing the request;
    local expiry or an unknown outcome never does), nothing was received, and the request is a fresh
    instruction: an Idempotency-Key never used for this payment. The new attempt gets its own number
    (attempt_no), reference and sealed contact, and the payment returns to awaiting_payment. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 403 mode_disabled (channel not
    enabled: payment_initiation_enabled off - production - or the contact keys or a collection account
    not configured), 403 payer_only (the supplier starting a prompt or checkout), 403 approval_required,
    404 not_found, 409 instruction_pending (an instruction is already open; never sent twice), 409
    invalid_state, 409 previous_attempt_not_terminal (the latest attempt is not confirmed final by the
    provider), 409 new_attempt_not_allowed (money was reported, the payment is closed, under a money
    review or expired), 409 instruction_not_fresh (the Idempotency-Key was already used for an attempt
    of this payment), 409 attempt_limit_reached (attempt 9 was the last), 422
    payment_destination_unverified (merchant-direct without a verified destination version), 422
    validation_failed (including not_for_this_payment: a prompt or checkout for a payment that is not
    controlled collection; amount_not_whole_shillings: an M-Pesa prompt for cents).

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentInstructionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentInstruction]
    """

    kwargs = _get_kwargs(
        payment_id=payment_id,
        body=body,
        tubebe_approval=tubebe_approval,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    payment_id: str,
    *,
    client: AuthenticatedClient,
    body: PaymentInstructionCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentInstruction | None:
    """Get how to pay - Paybill and reference, a bank reference, cash on delivery, or start an M-Pesa
    prompt or card checkout (emits payment.instruction_issued)

     Moves the payment to awaiting_payment. An instruction is never evidence of payment. Class A3 with a
    mandatory human approval (Tubebe-Approval); AI agent credentials may not call it. mpesa_stk and
    card_checkout are asynchronous (DS-173; ADR-RAIL-09): the payer (the buyer) sends only the contact
    the method needs (payer_phone for mpesa_stk, payer_email for card_checkout; the other is refused);
    the request commits the queued instruction, the sealed contact and the provider attempt together and
    answers 202; a worker sends the attempt once, and payment.initiation shows how far it got (GET
    /payments/{payment_id}). The approval never carries the contact: request it without payer_phone or
    payer_email (422 personal_data_not_allowed otherwise); the call is compared with it without them. A
    NEW ATTEMPT (DS-174 E-1; automatic re-initiation stays disabled): on a payment that already had an
    mpesa_stk or card_checkout attempt, the payer may start another one only when the provider's own
    answer confirmed the latest attempt final and unpaid (payment.initiation.terminal,
    new_attempt_allowed: Tubebe's STK Query or Paystack Verify, or the provider refusing the request;
    local expiry or an unknown outcome never does), nothing was received, and the request is a fresh
    instruction: an Idempotency-Key never used for this payment. The new attempt gets its own number
    (attempt_no), reference and sealed contact, and the payment returns to awaiting_payment. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 403 mode_disabled (channel not
    enabled: payment_initiation_enabled off - production - or the contact keys or a collection account
    not configured), 403 payer_only (the supplier starting a prompt or checkout), 403 approval_required,
    404 not_found, 409 instruction_pending (an instruction is already open; never sent twice), 409
    invalid_state, 409 previous_attempt_not_terminal (the latest attempt is not confirmed final by the
    provider), 409 new_attempt_not_allowed (money was reported, the payment is closed, under a money
    review or expired), 409 instruction_not_fresh (the Idempotency-Key was already used for an attempt
    of this payment), 409 attempt_limit_reached (attempt 9 was the last), 422
    payment_destination_unverified (merchant-direct without a verified destination version), 422
    validation_failed (including not_for_this_payment: a prompt or checkout for a payment that is not
    controlled collection; amount_not_whole_shillings: an M-Pesa prompt for cents).

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentInstructionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentInstruction
    """

    return (
        await asyncio_detailed(
            payment_id=payment_id,
            client=client,
            body=body,
            tubebe_approval=tubebe_approval,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
