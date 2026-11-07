# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.quote_acceptance_create import QuoteAcceptanceCreate
from ...models.quote_link import QuoteLink
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: QuoteAcceptanceCreate,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/quote/acceptance",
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
    *,
    client: AuthenticatedClient | Client,
    body: QuoteAcceptanceCreate,
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """Accept the quote (once)

     Accepts the quote on its link, once: the link is used up (by an acceptance or a decline). Records
    the acceptance (the contact Tubebe sent it to, the terms_version shown, the time) and moves the
    request for information to accepted, in one transaction. Creates no organisation, contract or
    charge: Tubebe completes onboarding and the checks on the business (KYB) next, then the contract
    (DS-313). 409 quote_accepted when it was already accepted, quote_declined when it was declined; 410
    quote_link_gone as for GET /quote; 422 when terms_version is not the one GET /quote shows. The token
    as for GET /quote, or as "token" in the body. Audited (the network range, never the address or the
    token). While quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (QuoteAcceptanceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[QuoteLink]
    """

    kwargs = _get_kwargs(
        body=body,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: QuoteAcceptanceCreate,
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """Accept the quote (once)

     Accepts the quote on its link, once: the link is used up (by an acceptance or a decline). Records
    the acceptance (the contact Tubebe sent it to, the terms_version shown, the time) and moves the
    request for information to accepted, in one transaction. Creates no organisation, contract or
    charge: Tubebe completes onboarding and the checks on the business (KYB) next, then the contract
    (DS-313). 409 quote_accepted when it was already accepted, quote_declined when it was declined; 410
    quote_link_gone as for GET /quote; 422 when terms_version is not the one GET /quote shows. The token
    as for GET /quote, or as "token" in the body. Audited (the network range, never the address or the
    token). While quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (QuoteAcceptanceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        QuoteLink
    """

    return sync_detailed(
        client=client,
        body=body,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: QuoteAcceptanceCreate,
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """Accept the quote (once)

     Accepts the quote on its link, once: the link is used up (by an acceptance or a decline). Records
    the acceptance (the contact Tubebe sent it to, the terms_version shown, the time) and moves the
    request for information to accepted, in one transaction. Creates no organisation, contract or
    charge: Tubebe completes onboarding and the checks on the business (KYB) next, then the contract
    (DS-313). 409 quote_accepted when it was already accepted, quote_declined when it was declined; 410
    quote_link_gone as for GET /quote; 422 when terms_version is not the one GET /quote shows. The token
    as for GET /quote, or as "token" in the body. Audited (the network range, never the address or the
    token). While quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (QuoteAcceptanceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[QuoteLink]
    """

    kwargs = _get_kwargs(
        body=body,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: QuoteAcceptanceCreate,
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """Accept the quote (once)

     Accepts the quote on its link, once: the link is used up (by an acceptance or a decline). Records
    the acceptance (the contact Tubebe sent it to, the terms_version shown, the time) and moves the
    request for information to accepted, in one transaction. Creates no organisation, contract or
    charge: Tubebe completes onboarding and the checks on the business (KYB) next, then the contract
    (DS-313). 409 quote_accepted when it was already accepted, quote_declined when it was declined; 410
    quote_link_gone as for GET /quote; 422 when terms_version is not the one GET /quote shows. The token
    as for GET /quote, or as "token" in the body. Audited (the network range, never the address or the
    token). While quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (QuoteAcceptanceCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        QuoteLink
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_version=tubebe_version,
        )
    ).parsed
