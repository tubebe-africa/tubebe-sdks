# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.partner_application_create import PartnerApplicationCreate
from ...models.partner_application_receipt import PartnerApplicationReceipt
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: PartnerApplicationCreate,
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
        "url": "/partner-applications",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PartnerApplicationReceipt | None:
    if response.status_code == 202:
        response_202 = PartnerApplicationReceipt.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PartnerApplicationReceipt]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PartnerApplicationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PartnerApplicationReceipt]:
    """Apply to become a Tubebe partner (no account needed)

     Public and unauthenticated. Limited to 5 per hour per network (429 with Retry-After). The answer is
    always 202 with the same receipt, whether the application is new or a duplicate: it never says
    whether an organisation or an e-mail is known. Submitting grants nothing (no account, credential,
    verified status, entitlement or listing right). At most 32 KiB, plain text, no uploads; the website
    is never fetched. Version 2 (the four-screen application of the partner framework v1.0: tracks,
    partner categories, identity, capabilities by track, proposition, listing interest, readiness,
    commercial interest) is additive: the version 1 body stays valid. The server stores an internal
    triage (route, fit score) with the application; it is never returned here and never a decision.
    While partner_intake_enabled is off this operation answers 404 exactly as an unknown path (text, not
    a problem), before any authentication or database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PartnerApplicationCreate): "Become a partner". Version 1 (the minimal body: legal
            name, country, contact, roles_requested, consent) stays valid as it was. A body that
            carries any other field below is a version 2 application, which must also name tracks,
            primary_track, partner_categories (or roles_requested, mapped one to one onto categories),
            declaration_accurate true and consent_text_version partners-applicant-notice@5 (or @3,
            from a form shown before @5). Every field is checked on the server (any other notice: 422
            must_be_partners-applicant-notice@5); free text is plain text; there are no uploads, keys,
            passwords or reports. Submitting grants nothing: no account, credential, partner status,
            certification, listing or right to transact.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PartnerApplicationReceipt]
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
    client: AuthenticatedClient | Client,
    body: PartnerApplicationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PartnerApplicationReceipt | None:
    """Apply to become a Tubebe partner (no account needed)

     Public and unauthenticated. Limited to 5 per hour per network (429 with Retry-After). The answer is
    always 202 with the same receipt, whether the application is new or a duplicate: it never says
    whether an organisation or an e-mail is known. Submitting grants nothing (no account, credential,
    verified status, entitlement or listing right). At most 32 KiB, plain text, no uploads; the website
    is never fetched. Version 2 (the four-screen application of the partner framework v1.0: tracks,
    partner categories, identity, capabilities by track, proposition, listing interest, readiness,
    commercial interest) is additive: the version 1 body stays valid. The server stores an internal
    triage (route, fit score) with the application; it is never returned here and never a decision.
    While partner_intake_enabled is off this operation answers 404 exactly as an unknown path (text, not
    a problem), before any authentication or database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PartnerApplicationCreate): "Become a partner". Version 1 (the minimal body: legal
            name, country, contact, roles_requested, consent) stays valid as it was. A body that
            carries any other field below is a version 2 application, which must also name tracks,
            primary_track, partner_categories (or roles_requested, mapped one to one onto categories),
            declaration_accurate true and consent_text_version partners-applicant-notice@5 (or @3,
            from a form shown before @5). Every field is checked on the server (any other notice: 422
            must_be_partners-applicant-notice@5); free text is plain text; there are no uploads, keys,
            passwords or reports. Submitting grants nothing: no account, credential, partner status,
            certification, listing or right to transact.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PartnerApplicationReceipt
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PartnerApplicationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PartnerApplicationReceipt]:
    """Apply to become a Tubebe partner (no account needed)

     Public and unauthenticated. Limited to 5 per hour per network (429 with Retry-After). The answer is
    always 202 with the same receipt, whether the application is new or a duplicate: it never says
    whether an organisation or an e-mail is known. Submitting grants nothing (no account, credential,
    verified status, entitlement or listing right). At most 32 KiB, plain text, no uploads; the website
    is never fetched. Version 2 (the four-screen application of the partner framework v1.0: tracks,
    partner categories, identity, capabilities by track, proposition, listing interest, readiness,
    commercial interest) is additive: the version 1 body stays valid. The server stores an internal
    triage (route, fit score) with the application; it is never returned here and never a decision.
    While partner_intake_enabled is off this operation answers 404 exactly as an unknown path (text, not
    a problem), before any authentication or database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PartnerApplicationCreate): "Become a partner". Version 1 (the minimal body: legal
            name, country, contact, roles_requested, consent) stays valid as it was. A body that
            carries any other field below is a version 2 application, which must also name tracks,
            primary_track, partner_categories (or roles_requested, mapped one to one onto categories),
            declaration_accurate true and consent_text_version partners-applicant-notice@5 (or @3,
            from a form shown before @5). Every field is checked on the server (any other notice: 422
            must_be_partners-applicant-notice@5); free text is plain text; there are no uploads, keys,
            passwords or reports. Submitting grants nothing: no account, credential, partner status,
            certification, listing or right to transact.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PartnerApplicationReceipt]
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
    client: AuthenticatedClient | Client,
    body: PartnerApplicationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PartnerApplicationReceipt | None:
    """Apply to become a Tubebe partner (no account needed)

     Public and unauthenticated. Limited to 5 per hour per network (429 with Retry-After). The answer is
    always 202 with the same receipt, whether the application is new or a duplicate: it never says
    whether an organisation or an e-mail is known. Submitting grants nothing (no account, credential,
    verified status, entitlement or listing right). At most 32 KiB, plain text, no uploads; the website
    is never fetched. Version 2 (the four-screen application of the partner framework v1.0: tracks,
    partner categories, identity, capabilities by track, proposition, listing interest, readiness,
    commercial interest) is additive: the version 1 body stays valid. The server stores an internal
    triage (route, fit score) with the application; it is never returned here and never a decision.
    While partner_intake_enabled is off this operation answers 404 exactly as an unknown path (text, not
    a problem), before any authentication or database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PartnerApplicationCreate): "Become a partner". Version 1 (the minimal body: legal
            name, country, contact, roles_requested, consent) stays valid as it was. A body that
            carries any other field below is a version 2 application, which must also name tracks,
            primary_track, partner_categories (or roles_requested, mapped one to one onto categories),
            declaration_accurate true and consent_text_version partners-applicant-notice@5 (or @3,
            from a form shown before @5). Every field is checked on the server (any other notice: 422
            must_be_partners-applicant-notice@5); free text is plain text; there are no uploads, keys,
            passwords or reports. Submitting grants nothing: no account, credential, partner status,
            certification, listing or right to transact.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PartnerApplicationReceipt
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
