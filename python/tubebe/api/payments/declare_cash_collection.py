# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cash_declaration_create import CashDeclarationCreate
from ...models.payment_evidence import PaymentEvidence
from ...types import UNSET, Response, Unset


def _get_kwargs(
    payment_id: str,
    *,
    body: CashDeclarationCreate,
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
        "url": "/payments/{payment_id}/cash-declarations".format(
            payment_id=quote(str(payment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PaymentEvidence | None:
    if response.status_code == 201:
        response_201 = PaymentEvidence.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PaymentEvidence]:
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
    body: CashDeclarationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentEvidence]:
    """Declare cash collected on delivery or handed over to the supplier (tier cash_attested; emits
    cash.collection_declared or cash.handover_acknowledged)

     Cash on delivery is evidence of a cash handover, never of funds collected by Tubebe (advised
    register #30): the payment stays received_unverified with tier cash_attested and the invoice is not
    paid. Off in production until the pilot (cod_enabled). Class A3 with a mandatory human approval
    (Tubebe-Approval); AI agent credentials may not call it. Errors: 403 mode_disabled while
    payments_core_enabled is off (production: off). 403 mode_disabled (cod_enabled off), 403
    approval_required, 403 not_permitted (not the supplier), 404 not_found, 409 not_cod_payment, 409
    declaration_duplicate, 409 invalid_state, 422 validation_failed.

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CashDeclarationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentEvidence]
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
    body: CashDeclarationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentEvidence | None:
    """Declare cash collected on delivery or handed over to the supplier (tier cash_attested; emits
    cash.collection_declared or cash.handover_acknowledged)

     Cash on delivery is evidence of a cash handover, never of funds collected by Tubebe (advised
    register #30): the payment stays received_unverified with tier cash_attested and the invoice is not
    paid. Off in production until the pilot (cod_enabled). Class A3 with a mandatory human approval
    (Tubebe-Approval); AI agent credentials may not call it. Errors: 403 mode_disabled while
    payments_core_enabled is off (production: off). 403 mode_disabled (cod_enabled off), 403
    approval_required, 403 not_permitted (not the supplier), 404 not_found, 409 not_cod_payment, 409
    declaration_duplicate, 409 invalid_state, 422 validation_failed.

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CashDeclarationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentEvidence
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
    body: CashDeclarationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentEvidence]:
    """Declare cash collected on delivery or handed over to the supplier (tier cash_attested; emits
    cash.collection_declared or cash.handover_acknowledged)

     Cash on delivery is evidence of a cash handover, never of funds collected by Tubebe (advised
    register #30): the payment stays received_unverified with tier cash_attested and the invoice is not
    paid. Off in production until the pilot (cod_enabled). Class A3 with a mandatory human approval
    (Tubebe-Approval); AI agent credentials may not call it. Errors: 403 mode_disabled while
    payments_core_enabled is off (production: off). 403 mode_disabled (cod_enabled off), 403
    approval_required, 403 not_permitted (not the supplier), 404 not_found, 409 not_cod_payment, 409
    declaration_duplicate, 409 invalid_state, 422 validation_failed.

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CashDeclarationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentEvidence]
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
    body: CashDeclarationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentEvidence | None:
    """Declare cash collected on delivery or handed over to the supplier (tier cash_attested; emits
    cash.collection_declared or cash.handover_acknowledged)

     Cash on delivery is evidence of a cash handover, never of funds collected by Tubebe (advised
    register #30): the payment stays received_unverified with tier cash_attested and the invoice is not
    paid. Off in production until the pilot (cod_enabled). Class A3 with a mandatory human approval
    (Tubebe-Approval); AI agent credentials may not call it. Errors: 403 mode_disabled while
    payments_core_enabled is off (production: off). 403 mode_disabled (cod_enabled off), 403
    approval_required, 403 not_permitted (not the supplier), 404 not_found, 409 not_cod_payment, 409
    declaration_duplicate, 409 invalid_state, 422 validation_failed.

    Args:
        payment_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CashDeclarationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentEvidence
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
