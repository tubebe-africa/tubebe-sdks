# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.payment import Payment
from ...models.payment_create import PaymentCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PaymentCreate,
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
        "url": "/payments",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Payment | None:
    if response.status_code == 201:
        response_201 = Payment.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: PaymentCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Payment]:
    """Request a payment of an invoice or trade (emits payment.requested)

     Creates the Payment trade object in requested (ADR-RAIL-01). The server resolves the mode from the
    flags of both parties and the environment; preferred_mode is a hint only. Class A3 with a mandatory
    human approval: send Tubebe-Approval with an approval of payment.create for this exact body, decided
    by another principal (403 approval_required otherwise); AI agent credentials may not call it (403
    not_available_to_ai). A payment never completes the trade and never changes its value. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 403 mode_disabled (no mode, or
    cash on delivery, enabled for both parties), 403 approval_required, 404 not_found (invoice or trade
    not visible), 409 payment_already_open (an open payment covers the invoice or trade), 409
    invalid_state (the invoice is not issued or validated, or already paid; the trade is cancelled), 422
    intent_amount_mismatch (more than the amount due), 422 payment_destination_unverified (merchant-
    direct without a verified destination of the supplier), 422 validation_failed.

    Args:
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentCreate): Exactly one of invoice_id or trade_id (422 otherwise); amount is
            required with trade_id and defaults to the invoice's amount due, never more (422
            intent_amount_mismatch).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Payment]
    """

    kwargs = _get_kwargs(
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
    *,
    client: AuthenticatedClient,
    body: PaymentCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Payment | None:
    """Request a payment of an invoice or trade (emits payment.requested)

     Creates the Payment trade object in requested (ADR-RAIL-01). The server resolves the mode from the
    flags of both parties and the environment; preferred_mode is a hint only. Class A3 with a mandatory
    human approval: send Tubebe-Approval with an approval of payment.create for this exact body, decided
    by another principal (403 approval_required otherwise); AI agent credentials may not call it (403
    not_available_to_ai). A payment never completes the trade and never changes its value. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 403 mode_disabled (no mode, or
    cash on delivery, enabled for both parties), 403 approval_required, 404 not_found (invoice or trade
    not visible), 409 payment_already_open (an open payment covers the invoice or trade), 409
    invalid_state (the invoice is not issued or validated, or already paid; the trade is cancelled), 422
    intent_amount_mismatch (more than the amount due), 422 payment_destination_unverified (merchant-
    direct without a verified destination of the supplier), 422 validation_failed.

    Args:
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentCreate): Exactly one of invoice_id or trade_id (422 otherwise); amount is
            required with trade_id and defaults to the invoice's amount due, never more (422
            intent_amount_mismatch).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Payment
    """

    return sync_detailed(
        client=client,
        body=body,
        tubebe_approval=tubebe_approval,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PaymentCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Payment]:
    """Request a payment of an invoice or trade (emits payment.requested)

     Creates the Payment trade object in requested (ADR-RAIL-01). The server resolves the mode from the
    flags of both parties and the environment; preferred_mode is a hint only. Class A3 with a mandatory
    human approval: send Tubebe-Approval with an approval of payment.create for this exact body, decided
    by another principal (403 approval_required otherwise); AI agent credentials may not call it (403
    not_available_to_ai). A payment never completes the trade and never changes its value. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 403 mode_disabled (no mode, or
    cash on delivery, enabled for both parties), 403 approval_required, 404 not_found (invoice or trade
    not visible), 409 payment_already_open (an open payment covers the invoice or trade), 409
    invalid_state (the invoice is not issued or validated, or already paid; the trade is cancelled), 422
    intent_amount_mismatch (more than the amount due), 422 payment_destination_unverified (merchant-
    direct without a verified destination of the supplier), 422 validation_failed.

    Args:
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentCreate): Exactly one of invoice_id or trade_id (422 otherwise); amount is
            required with trade_id and defaults to the invoice's amount due, never more (422
            intent_amount_mismatch).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Payment]
    """

    kwargs = _get_kwargs(
        body=body,
        tubebe_approval=tubebe_approval,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PaymentCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Payment | None:
    """Request a payment of an invoice or trade (emits payment.requested)

     Creates the Payment trade object in requested (ADR-RAIL-01). The server resolves the mode from the
    flags of both parties and the environment; preferred_mode is a hint only. Class A3 with a mandatory
    human approval: send Tubebe-Approval with an approval of payment.create for this exact body, decided
    by another principal (403 approval_required otherwise); AI agent credentials may not call it (403
    not_available_to_ai). A payment never completes the trade and never changes its value. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 403 mode_disabled (no mode, or
    cash on delivery, enabled for both parties), 403 approval_required, 404 not_found (invoice or trade
    not visible), 409 payment_already_open (an open payment covers the invoice or trade), 409
    invalid_state (the invoice is not issued or validated, or already paid; the trade is cancelled), 422
    intent_amount_mismatch (more than the amount due), 422 payment_destination_unverified (merchant-
    direct without a verified destination of the supplier), 422 validation_failed.

    Args:
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentCreate): Exactly one of invoice_id or trade_id (422 otherwise); amount is
            required with trade_id and defaults to the invoice's amount due, never more (422
            intent_amount_mismatch).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Payment
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_approval=tubebe_approval,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
