# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.payment_destination import PaymentDestination
from ...models.payment_destination_create import PaymentDestinationCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    destination_id: str,
    *,
    body: PaymentDestinationCreate,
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
        "url": "/payment-destinations/{destination_id}/versions".format(
            destination_id=quote(str(destination_id), safe=""),
        ),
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
    destination_id: str,
    *,
    client: AuthenticatedClient,
    body: PaymentDestinationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentDestination]:
    """Change a destination by creating a new version (emits payment_destination.changed)

     People only (Tubebe API exposure policy, layer 2: no API key may change where money goes): a person
    signed in to Tubebe ID (the Workspace) whose role holds payment_destinations:write (finance or
    admin), with a step-up authentication and a sign-in within the last 15 minutes. Every API key,
    developer kit key and machine client is refused with 403 person_required whatever its token carries,
    and no key can be issued with this scope; reads stay open to the owning organisation's keys
    (payment_destinations:read). Send If-Match with the destination's current ETag. Dual approval: the
    person's step-up, and a mandatory approval of payment_destination.change decided by another
    principal of your organisation (the requester never counts); then Tubebe's own maker and external
    checker-only authoriser (DS-167), out-of-band confirmation through a contact on file before the
    request, alerts to the organisation, and a risk-tiered cooling-off (ADR-RAIL-07). Payments already
    made keep the version they pinned; nothing is redirected. Errors: 401 fresh_sign_in_required, 403
    mode_disabled while payments_core_enabled is off (production: off). 403 person_required, 403
    role_not_permitted, 403 step_up_required, 403 approval_required, 404 not_found, 409
    destination_change_pending (a version is still being verified), 409 invalid_state (retired), 412
    precondition_failed, 422 validation_failed (the scheme is kept).

    Args:
        destination_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentDestinationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentDestination]
    """

    kwargs = _get_kwargs(
        destination_id=destination_id,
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
    destination_id: str,
    *,
    client: AuthenticatedClient,
    body: PaymentDestinationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentDestination | None:
    """Change a destination by creating a new version (emits payment_destination.changed)

     People only (Tubebe API exposure policy, layer 2: no API key may change where money goes): a person
    signed in to Tubebe ID (the Workspace) whose role holds payment_destinations:write (finance or
    admin), with a step-up authentication and a sign-in within the last 15 minutes. Every API key,
    developer kit key and machine client is refused with 403 person_required whatever its token carries,
    and no key can be issued with this scope; reads stay open to the owning organisation's keys
    (payment_destinations:read). Send If-Match with the destination's current ETag. Dual approval: the
    person's step-up, and a mandatory approval of payment_destination.change decided by another
    principal of your organisation (the requester never counts); then Tubebe's own maker and external
    checker-only authoriser (DS-167), out-of-band confirmation through a contact on file before the
    request, alerts to the organisation, and a risk-tiered cooling-off (ADR-RAIL-07). Payments already
    made keep the version they pinned; nothing is redirected. Errors: 401 fresh_sign_in_required, 403
    mode_disabled while payments_core_enabled is off (production: off). 403 person_required, 403
    role_not_permitted, 403 step_up_required, 403 approval_required, 404 not_found, 409
    destination_change_pending (a version is still being verified), 409 invalid_state (retired), 412
    precondition_failed, 422 validation_failed (the scheme is kept).

    Args:
        destination_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentDestinationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentDestination
    """

    return sync_detailed(
        destination_id=destination_id,
        client=client,
        body=body,
        tubebe_approval=tubebe_approval,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    destination_id: str,
    *,
    client: AuthenticatedClient,
    body: PaymentDestinationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentDestination]:
    """Change a destination by creating a new version (emits payment_destination.changed)

     People only (Tubebe API exposure policy, layer 2: no API key may change where money goes): a person
    signed in to Tubebe ID (the Workspace) whose role holds payment_destinations:write (finance or
    admin), with a step-up authentication and a sign-in within the last 15 minutes. Every API key,
    developer kit key and machine client is refused with 403 person_required whatever its token carries,
    and no key can be issued with this scope; reads stay open to the owning organisation's keys
    (payment_destinations:read). Send If-Match with the destination's current ETag. Dual approval: the
    person's step-up, and a mandatory approval of payment_destination.change decided by another
    principal of your organisation (the requester never counts); then Tubebe's own maker and external
    checker-only authoriser (DS-167), out-of-band confirmation through a contact on file before the
    request, alerts to the organisation, and a risk-tiered cooling-off (ADR-RAIL-07). Payments already
    made keep the version they pinned; nothing is redirected. Errors: 401 fresh_sign_in_required, 403
    mode_disabled while payments_core_enabled is off (production: off). 403 person_required, 403
    role_not_permitted, 403 step_up_required, 403 approval_required, 404 not_found, 409
    destination_change_pending (a version is still being verified), 409 invalid_state (retired), 412
    precondition_failed, 422 validation_failed (the scheme is kept).

    Args:
        destination_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (PaymentDestinationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentDestination]
    """

    kwargs = _get_kwargs(
        destination_id=destination_id,
        body=body,
        tubebe_approval=tubebe_approval,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    destination_id: str,
    *,
    client: AuthenticatedClient,
    body: PaymentDestinationCreate,
    tubebe_approval: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentDestination | None:
    """Change a destination by creating a new version (emits payment_destination.changed)

     People only (Tubebe API exposure policy, layer 2: no API key may change where money goes): a person
    signed in to Tubebe ID (the Workspace) whose role holds payment_destinations:write (finance or
    admin), with a step-up authentication and a sign-in within the last 15 minutes. Every API key,
    developer kit key and machine client is refused with 403 person_required whatever its token carries,
    and no key can be issued with this scope; reads stay open to the owning organisation's keys
    (payment_destinations:read). Send If-Match with the destination's current ETag. Dual approval: the
    person's step-up, and a mandatory approval of payment_destination.change decided by another
    principal of your organisation (the requester never counts); then Tubebe's own maker and external
    checker-only authoriser (DS-167), out-of-band confirmation through a contact on file before the
    request, alerts to the organisation, and a risk-tiered cooling-off (ADR-RAIL-07). Payments already
    made keep the version they pinned; nothing is redirected. Errors: 401 fresh_sign_in_required, 403
    mode_disabled while payments_core_enabled is off (production: off). 403 person_required, 403
    role_not_permitted, 403 step_up_required, 403 approval_required, 404 not_found, 409
    destination_change_pending (a version is still being verified), 409 invalid_state (retired), 412
    precondition_failed, 422 validation_failed (the scheme is kept).

    Args:
        destination_id (str):
        tubebe_approval (str | Unset):
        idempotency_key (str | Unset):
        if_match (str | Unset):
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
            destination_id=destination_id,
            client=client,
            body=body,
            tubebe_approval=tubebe_approval,
            idempotency_key=idempotency_key,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
