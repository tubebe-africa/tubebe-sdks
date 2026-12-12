# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.quote_link import QuoteLink
from ...types import UNSET, Response, Unset


def _get_kwargs(
    quote_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/quotes/{quote_id}".format(
            quote_id=quote(str(quote_id), safe=""),
        ),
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
    quote_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """One quote Tubebe sent your organisation, as its link shows it

     The plan, its lines for a typical and the busiest month, the totals, the options priced apart, what
    is priced on the order form, the deadline, and the terms an acceptance names. 404 not_found when it
    is not your organisation's (or is a draft, withdrawn, or answered more than 90 days ago). While
    quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        quote_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[QuoteLink]
    """

    kwargs = _get_kwargs(
        quote_id=quote_id,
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
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """One quote Tubebe sent your organisation, as its link shows it

     The plan, its lines for a typical and the busiest month, the totals, the options priced apart, what
    is priced on the order form, the deadline, and the terms an acceptance names. 404 not_found when it
    is not your organisation's (or is a draft, withdrawn, or answered more than 90 days ago). While
    quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        quote_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        QuoteLink
    """

    return sync_detailed(
        quote_id=quote_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    quote_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """One quote Tubebe sent your organisation, as its link shows it

     The plan, its lines for a typical and the busiest month, the totals, the options priced apart, what
    is priced on the order form, the deadline, and the terms an acceptance names. 404 not_found when it
    is not your organisation's (or is a draft, withdrawn, or answered more than 90 days ago). While
    quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        quote_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[QuoteLink]
    """

    kwargs = _get_kwargs(
        quote_id=quote_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    quote_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """One quote Tubebe sent your organisation, as its link shows it

     The plan, its lines for a typical and the busiest month, the totals, the options priced apart, what
    is priced on the order form, the deadline, and the terms an acceptance names. 404 not_found when it
    is not your organisation's (or is a draft, withdrawn, or answered more than 90 days ago). While
    quotes_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        quote_id (str):
        tubebe_version (str | Unset):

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
            tubebe_version=tubebe_version,
        )
    ).parsed
