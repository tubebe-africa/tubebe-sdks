# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.quote_decline_create import QuoteDeclineCreate
from ...models.quote_link import QuoteLink
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: QuoteDeclineCreate | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/quote/decline",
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
    *,
    client: AuthenticatedClient | Client,
    body: QuoteDeclineCreate | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """Decline the quote (once)

     Declines the quote on its link, with an optional reason in the contact's words (DS-317), under the
    acceptance's rule: once, and the link is then used up. Records the decline and moves the request for
    information to declined, which is final, in one transaction. 409 quote_declined when it was already
    declined, quote_accepted when it was accepted; 410 quote_link_gone as for GET /quote; 422 for a
    reason over 500 characters. The token as for GET /quote, or as "token" in the body. Audited (the
    network range, never the address, the token or the reason). While quotes_enabled is off this
    operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (QuoteDeclineCreate | Unset):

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
    body: QuoteDeclineCreate | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """Decline the quote (once)

     Declines the quote on its link, with an optional reason in the contact's words (DS-317), under the
    acceptance's rule: once, and the link is then used up. Records the decline and moves the request for
    information to declined, which is final, in one transaction. 409 quote_declined when it was already
    declined, quote_accepted when it was accepted; 410 quote_link_gone as for GET /quote; 422 for a
    reason over 500 characters. The token as for GET /quote, or as "token" in the body. Audited (the
    network range, never the address, the token or the reason). While quotes_enabled is off this
    operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (QuoteDeclineCreate | Unset):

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
    body: QuoteDeclineCreate | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[QuoteLink]:
    """Decline the quote (once)

     Declines the quote on its link, with an optional reason in the contact's words (DS-317), under the
    acceptance's rule: once, and the link is then used up. Records the decline and moves the request for
    information to declined, which is final, in one transaction. 409 quote_declined when it was already
    declined, quote_accepted when it was accepted; 410 quote_link_gone as for GET /quote; 422 for a
    reason over 500 characters. The token as for GET /quote, or as "token" in the body. Audited (the
    network range, never the address, the token or the reason). While quotes_enabled is off this
    operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (QuoteDeclineCreate | Unset):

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
    body: QuoteDeclineCreate | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> QuoteLink | None:
    """Decline the quote (once)

     Declines the quote on its link, with an optional reason in the contact's words (DS-317), under the
    acceptance's rule: once, and the link is then used up. Records the decline and moves the request for
    information to declined, which is final, in one transaction. 409 quote_declined when it was already
    declined, quote_accepted when it was accepted; 410 quote_link_gone as for GET /quote; 422 for a
    reason over 500 characters. The token as for GET /quote, or as "token" in the body. Audited (the
    network range, never the address, the token or the reason). While quotes_enabled is off this
    operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (QuoteDeclineCreate | Unset):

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
