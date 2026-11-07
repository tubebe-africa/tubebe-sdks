# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.payment_destination import PaymentDestination
from ...models.payment_destination_create import PaymentDestinationCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PaymentDestinationCreate,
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
        "url": "/payment-destinations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PaymentDestination | None:
    if response.status_code == 201:
        response_201 = PaymentDestination.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PaymentDestination]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PaymentDestinationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentDestination]:
    """Register a destination - your own Paybill, Till, bank account or M-Pesa number (emits
    payment_destination.created)

     People only (Tubebe API exposure policy, layer 2: no API key may change where money goes): a person
    signed in to Tubebe ID (the Workspace) whose role holds payment_destinations:write (finance or
    admin), with a step-up authentication and a sign-in within the last 15 minutes. Every API key,
    developer kit key and machine client is refused with 403 person_required whatever its token carries,
    and no key can be issued with this scope; reads stay open to the owning organisation's keys
    (payment_destinations:read). Version 1 starts pending_verification: it is used for payments or
    payouts only once Tubebe has verified the ownership evidence (two people: a maker and an external
    checker-only authoriser, DS-167), confirmed the change out of band through a contact on file before
    the request, and the cooling-off has passed (ADR-RAIL-07). An approval is needed when the approval
    policy asks for one. Errors: 401 fresh_sign_in_required (WWW-Authenticate gives max_age), 403
    mode_disabled while payments_core_enabled is off (production: off). 403 person_required, 403
    role_not_permitted, 403 step_up_required, 403 approval_required, 409 invalid_state, 422
    validation_failed.

    Args:
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentDestinationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentDestination]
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
    body: PaymentDestinationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentDestination | None:
    """Register a destination - your own Paybill, Till, bank account or M-Pesa number (emits
    payment_destination.created)

     People only (Tubebe API exposure policy, layer 2: no API key may change where money goes): a person
    signed in to Tubebe ID (the Workspace) whose role holds payment_destinations:write (finance or
    admin), with a step-up authentication and a sign-in within the last 15 minutes. Every API key,
    developer kit key and machine client is refused with 403 person_required whatever its token carries,
    and no key can be issued with this scope; reads stay open to the owning organisation's keys
    (payment_destinations:read). Version 1 starts pending_verification: it is used for payments or
    payouts only once Tubebe has verified the ownership evidence (two people: a maker and an external
    checker-only authoriser, DS-167), confirmed the change out of band through a contact on file before
    the request, and the cooling-off has passed (ADR-RAIL-07). An approval is needed when the approval
    policy asks for one. Errors: 401 fresh_sign_in_required (WWW-Authenticate gives max_age), 403
    mode_disabled while payments_core_enabled is off (production: off). 403 person_required, 403
    role_not_permitted, 403 step_up_required, 403 approval_required, 409 invalid_state, 422
    validation_failed.

    Args:
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentDestinationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentDestination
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
    body: PaymentDestinationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentDestination]:
    """Register a destination - your own Paybill, Till, bank account or M-Pesa number (emits
    payment_destination.created)

     People only (Tubebe API exposure policy, layer 2: no API key may change where money goes): a person
    signed in to Tubebe ID (the Workspace) whose role holds payment_destinations:write (finance or
    admin), with a step-up authentication and a sign-in within the last 15 minutes. Every API key,
    developer kit key and machine client is refused with 403 person_required whatever its token carries,
    and no key can be issued with this scope; reads stay open to the owning organisation's keys
    (payment_destinations:read). Version 1 starts pending_verification: it is used for payments or
    payouts only once Tubebe has verified the ownership evidence (two people: a maker and an external
    checker-only authoriser, DS-167), confirmed the change out of band through a contact on file before
    the request, and the cooling-off has passed (ADR-RAIL-07). An approval is needed when the approval
    policy asks for one. Errors: 401 fresh_sign_in_required (WWW-Authenticate gives max_age), 403
    mode_disabled while payments_core_enabled is off (production: off). 403 person_required, 403
    role_not_permitted, 403 step_up_required, 403 approval_required, 409 invalid_state, 422
    validation_failed.

    Args:
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentDestinationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentDestination]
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
    body: PaymentDestinationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentDestination | None:
    """Register a destination - your own Paybill, Till, bank account or M-Pesa number (emits
    payment_destination.created)

     People only (Tubebe API exposure policy, layer 2: no API key may change where money goes): a person
    signed in to Tubebe ID (the Workspace) whose role holds payment_destinations:write (finance or
    admin), with a step-up authentication and a sign-in within the last 15 minutes. Every API key,
    developer kit key and machine client is refused with 403 person_required whatever its token carries,
    and no key can be issued with this scope; reads stay open to the owning organisation's keys
    (payment_destinations:read). Version 1 starts pending_verification: it is used for payments or
    payouts only once Tubebe has verified the ownership evidence (two people: a maker and an external
    checker-only authoriser, DS-167), confirmed the change out of band through a contact on file before
    the request, and the cooling-off has passed (ADR-RAIL-07). An approval is needed when the approval
    policy asks for one. Errors: 401 fresh_sign_in_required (WWW-Authenticate gives max_age), 403
    mode_disabled while payments_core_enabled is off (production: off). 403 person_required, 403
    role_not_permitted, 403 step_up_required, 403 approval_required, 409 invalid_state, 422
    validation_failed.

    Args:
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentDestinationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentDestination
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
