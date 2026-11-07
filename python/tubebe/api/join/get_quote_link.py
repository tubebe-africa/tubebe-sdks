# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.quote_link import QuoteLink
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/quote",
    }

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
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """Open a quote Tubebe sent you (the link token, no account)

     For the contact Tubebe e-mailed a quote after their request for information was answered.
    Authenticated by the link's single-use token in the header `Authorization: Quote <token>` (43
    characters), never in the URL. Returns the quote as sent: the plan, its lines for a typical and the
    busiest month (what is included, the extras), the totals, the options priced apart, what is priced
    on the order form, the deadline, and the terms an acceptance names. Reading does not use the link
    up. 401 quote_token_required without a token; 404 for an unknown token; 410 quote_link_gone when
    Tubebe replaced the quote, it passed its 30-day deadline unanswered (ask for a new quote), it was
    answered more than 90 days ago, or the Join request was closed or erased. Limited per link and per
    network (429 with Retry-After). While quotes_enabled is off this operation answers 404 exactly as an
    unknown path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[QuoteLink]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """Open a quote Tubebe sent you (the link token, no account)

     For the contact Tubebe e-mailed a quote after their request for information was answered.
    Authenticated by the link's single-use token in the header `Authorization: Quote <token>` (43
    characters), never in the URL. Returns the quote as sent: the plan, its lines for a typical and the
    busiest month (what is included, the extras), the totals, the options priced apart, what is priced
    on the order form, the deadline, and the terms an acceptance names. Reading does not use the link
    up. 401 quote_token_required without a token; 404 for an unknown token; 410 quote_link_gone when
    Tubebe replaced the quote, it passed its 30-day deadline unanswered (ask for a new quote), it was
    answered more than 90 days ago, or the Join request was closed or erased. Limited per link and per
    network (429 with Retry-After). While quotes_enabled is off this operation answers 404 exactly as an
    unknown path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        QuoteLink
    """

    return sync_detailed(
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """Open a quote Tubebe sent you (the link token, no account)

     For the contact Tubebe e-mailed a quote after their request for information was answered.
    Authenticated by the link's single-use token in the header `Authorization: Quote <token>` (43
    characters), never in the URL. Returns the quote as sent: the plan, its lines for a typical and the
    busiest month (what is included, the extras), the totals, the options priced apart, what is priced
    on the order form, the deadline, and the terms an acceptance names. Reading does not use the link
    up. 401 quote_token_required without a token; 404 for an unknown token; 410 quote_link_gone when
    Tubebe replaced the quote, it passed its 30-day deadline unanswered (ask for a new quote), it was
    answered more than 90 days ago, or the Join request was closed or erased. Limited per link and per
    network (429 with Retry-After). While quotes_enabled is off this operation answers 404 exactly as an
    unknown path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[QuoteLink]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """Open a quote Tubebe sent you (the link token, no account)

     For the contact Tubebe e-mailed a quote after their request for information was answered.
    Authenticated by the link's single-use token in the header `Authorization: Quote <token>` (43
    characters), never in the URL. Returns the quote as sent: the plan, its lines for a typical and the
    busiest month (what is included, the extras), the totals, the options priced apart, what is priced
    on the order form, the deadline, and the terms an acceptance names. Reading does not use the link
    up. 401 quote_token_required without a token; 404 for an unknown token; 410 quote_link_gone when
    Tubebe replaced the quote, it passed its 30-day deadline unanswered (ask for a new quote), it was
    answered more than 90 days ago, or the Join request was closed or erased. Limited per link and per
    network (429 with Retry-After). While quotes_enabled is off this operation answers 404 exactly as an
    unknown path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        QuoteLink
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
