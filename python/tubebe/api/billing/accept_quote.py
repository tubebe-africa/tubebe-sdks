# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.organization_quote_acceptance_create import (
    OrganizationQuoteAcceptanceCreate,
)
from ...models.quote_link import QuoteLink
from ...types import UNSET, Response, Unset


def _get_kwargs(
    quote_id: str,
    *,
    body: OrganizationQuoteAcceptanceCreate,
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
        "url": "/quotes/{quote_id}/acceptance".format(
            quote_id=quote(str(quote_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> QuoteLink | None:
    if response.status_code == 200:
        response_200 = QuoteLink.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[QuoteLink]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    quote_id: str,
    *,
    client: AuthenticatedClient,
    body: OrganizationQuoteAcceptanceCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """Accept a quote Tubebe sent your organisation (once)

     Accepts the quote as the person signed in (a member whose roles hold billing:write: admin or
    finance), with the terms_version GET /quotes/{quote_id} shows. Records the acceptance (that member,
    the terms version, the time), uses up the link Tubebe e-mailed for it (which then answers 409), and
    moves the request for information to accepted, in one transaction. Creates no contract or charge by
    itself: Tubebe makes the contract from the accepted quote next. 403 person_required for a machine
    client; 404 not_found when it is not your organisation's; 409 quote_accepted or quote_declined when
    it was answered (here or on the link); 410 quote_closed past its deadline; 422 when terms_version is
    not the one shown. Audited as you. While quotes_enabled is off this operation answers 404 exactly as
    an unknown path.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrganizationQuoteAcceptanceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[QuoteLink]
    """

    kwargs = _get_kwargs(
        quote_id=quote_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    quote_id: str,
    *,
    client: AuthenticatedClient,
    body: OrganizationQuoteAcceptanceCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """Accept a quote Tubebe sent your organisation (once)

     Accepts the quote as the person signed in (a member whose roles hold billing:write: admin or
    finance), with the terms_version GET /quotes/{quote_id} shows. Records the acceptance (that member,
    the terms version, the time), uses up the link Tubebe e-mailed for it (which then answers 409), and
    moves the request for information to accepted, in one transaction. Creates no contract or charge by
    itself: Tubebe makes the contract from the accepted quote next. 403 person_required for a machine
    client; 404 not_found when it is not your organisation's; 409 quote_accepted or quote_declined when
    it was answered (here or on the link); 410 quote_closed past its deadline; 422 when terms_version is
    not the one shown. Audited as you. While quotes_enabled is off this operation answers 404 exactly as
    an unknown path.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrganizationQuoteAcceptanceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        QuoteLink
    """

    return sync_detailed(
        quote_id=quote_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    quote_id: str,
    *,
    client: AuthenticatedClient,
    body: OrganizationQuoteAcceptanceCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """Accept a quote Tubebe sent your organisation (once)

     Accepts the quote as the person signed in (a member whose roles hold billing:write: admin or
    finance), with the terms_version GET /quotes/{quote_id} shows. Records the acceptance (that member,
    the terms version, the time), uses up the link Tubebe e-mailed for it (which then answers 409), and
    moves the request for information to accepted, in one transaction. Creates no contract or charge by
    itself: Tubebe makes the contract from the accepted quote next. 403 person_required for a machine
    client; 404 not_found when it is not your organisation's; 409 quote_accepted or quote_declined when
    it was answered (here or on the link); 410 quote_closed past its deadline; 422 when terms_version is
    not the one shown. Audited as you. While quotes_enabled is off this operation answers 404 exactly as
    an unknown path.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrganizationQuoteAcceptanceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[QuoteLink]
    """

    kwargs = _get_kwargs(
        quote_id=quote_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    quote_id: str,
    *,
    client: AuthenticatedClient,
    body: OrganizationQuoteAcceptanceCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """Accept a quote Tubebe sent your organisation (once)

     Accepts the quote as the person signed in (a member whose roles hold billing:write: admin or
    finance), with the terms_version GET /quotes/{quote_id} shows. Records the acceptance (that member,
    the terms version, the time), uses up the link Tubebe e-mailed for it (which then answers 409), and
    moves the request for information to accepted, in one transaction. Creates no contract or charge by
    itself: Tubebe makes the contract from the accepted quote next. 403 person_required for a machine
    client; 404 not_found when it is not your organisation's; 409 quote_accepted or quote_declined when
    it was answered (here or on the link); 410 quote_closed past its deadline; 422 when terms_version is
    not the one shown. Audited as you. While quotes_enabled is off this operation answers 404 exactly as
    an unknown path.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrganizationQuoteAcceptanceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        QuoteLink
    """

    return (
        await asyncio_detailed(
            quote_id=quote_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
