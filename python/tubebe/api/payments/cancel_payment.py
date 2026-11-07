# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.payment import Payment
from ...types import UNSET, Response, Unset


def _get_kwargs(
    payment_id: str,
    *,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/payments/{payment_id}/cancel".format(
            payment_id=quote(str(payment_id), safe=""),
        ),
    }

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
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Payment]:
    """Cancel a payment before any money is received (emits payment.cancelled)

     Allowed in requested and awaiting_payment only, and only while no instruction has an unknown
    provider outcome. Cancelling never cancels money at the provider: money arriving afterwards goes to
    pending_review, and a refund, if one is decided, is a separate approved refund (ADR-RAIL-08).
    Errors: 403 mode_disabled while payments_core_enabled is off (production: off). 404 not_found, 409
    instruction_outcome_unknown, 409 payment_not_cancellable, 412 precondition_failed (If-Match).

    Args:
        payment_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Payment]
    """

    kwargs = _get_kwargs(
        payment_id=payment_id,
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
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Payment | None:
    """Cancel a payment before any money is received (emits payment.cancelled)

     Allowed in requested and awaiting_payment only, and only while no instruction has an unknown
    provider outcome. Cancelling never cancels money at the provider: money arriving afterwards goes to
    pending_review, and a refund, if one is decided, is a separate approved refund (ADR-RAIL-08).
    Errors: 403 mode_disabled while payments_core_enabled is off (production: off). 404 not_found, 409
    instruction_outcome_unknown, 409 payment_not_cancellable, 412 precondition_failed (If-Match).

    Args:
        payment_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Payment
    """

    return sync_detailed(
        payment_id=payment_id,
        client=client,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    payment_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Payment]:
    """Cancel a payment before any money is received (emits payment.cancelled)

     Allowed in requested and awaiting_payment only, and only while no instruction has an unknown
    provider outcome. Cancelling never cancels money at the provider: money arriving afterwards goes to
    pending_review, and a refund, if one is decided, is a separate approved refund (ADR-RAIL-08).
    Errors: 403 mode_disabled while payments_core_enabled is off (production: off). 404 not_found, 409
    instruction_outcome_unknown, 409 payment_not_cancellable, 412 precondition_failed (If-Match).

    Args:
        payment_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Payment]
    """

    kwargs = _get_kwargs(
        payment_id=payment_id,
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
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Payment | None:
    """Cancel a payment before any money is received (emits payment.cancelled)

     Allowed in requested and awaiting_payment only, and only while no instruction has an unknown
    provider outcome. Cancelling never cancels money at the provider: money arriving afterwards goes to
    pending_review, and a refund, if one is decided, is a separate approved refund (ADR-RAIL-08).
    Errors: 403 mode_disabled while payments_core_enabled is off (production: off). 404 not_found, 409
    instruction_outcome_unknown, 409 payment_not_cancellable, 412 precondition_failed (If-Match).

    Args:
        payment_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):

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
            idempotency_key=idempotency_key,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
