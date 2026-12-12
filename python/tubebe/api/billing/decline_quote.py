# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.organization_quote_decline_create import OrganizationQuoteDeclineCreate
from ...models.quote_link import QuoteLink
from ...types import UNSET, Response, Unset


def _get_kwargs(
    quote_id: str,
    *,
    body: OrganizationQuoteDeclineCreate | Unset = UNSET,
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
        "url": "/quotes/{quote_id}/decline".format(
            quote_id=quote(str(quote_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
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
    body: OrganizationQuoteDeclineCreate | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """Decline a quote Tubebe sent your organisation (once)

     Declines the quote as the person signed in, with an optional reason in your words, under the
    acceptance's rule: once, the e-mailed link used up, and the request for information moved to
    declined (final), in one transaction. 403 person_required for a machine client; 404 not_found when
    it is not your organisation's; 409 quote_declined or quote_accepted when it was answered; 410
    quote_closed past its deadline; 422 for a reason over 500 characters. Audited as you (never the
    reason). While quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrganizationQuoteDeclineCreate | Unset):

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
    body: OrganizationQuoteDeclineCreate | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """Decline a quote Tubebe sent your organisation (once)

     Declines the quote as the person signed in, with an optional reason in your words, under the
    acceptance's rule: once, the e-mailed link used up, and the request for information moved to
    declined (final), in one transaction. 403 person_required for a machine client; 404 not_found when
    it is not your organisation's; 409 quote_declined or quote_accepted when it was answered; 410
    quote_closed past its deadline; 422 for a reason over 500 characters. Audited as you (never the
    reason). While quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrganizationQuoteDeclineCreate | Unset):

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
    body: OrganizationQuoteDeclineCreate | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """Decline a quote Tubebe sent your organisation (once)

     Declines the quote as the person signed in, with an optional reason in your words, under the
    acceptance's rule: once, the e-mailed link used up, and the request for information moved to
    declined (final), in one transaction. 403 person_required for a machine client; 404 not_found when
    it is not your organisation's; 409 quote_declined or quote_accepted when it was answered; 410
    quote_closed past its deadline; 422 for a reason over 500 characters. Audited as you (never the
    reason). While quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrganizationQuoteDeclineCreate | Unset):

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
    body: OrganizationQuoteDeclineCreate | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """Decline a quote Tubebe sent your organisation (once)

     Declines the quote as the person signed in, with an optional reason in your words, under the
    acceptance's rule: once, the e-mailed link used up, and the request for information moved to
    declined (final), in one transaction. 403 person_required for a machine client; 404 not_found when
    it is not your organisation's; 409 quote_declined or quote_accepted when it was answered; 410
    quote_closed past its deadline; 422 for a reason over 500 characters. Audited as you (never the
    reason). While quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        quote_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrganizationQuoteDeclineCreate | Unset):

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
