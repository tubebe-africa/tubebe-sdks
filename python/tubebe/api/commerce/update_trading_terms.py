# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.trading_terms import TradingTerms
from ...models.trading_terms_update import TradingTermsUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    trading_terms_id: str,
    *,
    body: TradingTermsUpdate,
    tubebe_approval: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_approval, Unset):
        headers["Tubebe-Approval"] = tubebe_approval

    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/trading-terms/{trading_terms_id}".format(
            trading_terms_id=quote(str(trading_terms_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> TradingTerms | None:
    if response.status_code == 200:
        response_200 = TradingTerms.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[TradingTerms]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trading_terms_id: str,
    *,
    client: AuthenticatedClient,
    body: TradingTermsUpdate,
    tubebe_approval: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[TradingTerms]:
    """Change your trading terms for a buyer (supplier only; emits trading_terms.updated)

     Applies to orders placed afterwards, and to automatic acceptances still pending. Orders already
    placed keep their payment terms.

    Args:
        trading_terms_id (str):
        tubebe_approval (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (TradingTermsUpdate): Change one or more terms; null clears an optional term.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TradingTerms]
    """

    kwargs = _get_kwargs(
        trading_terms_id=trading_terms_id,
        body=body,
        tubebe_approval=tubebe_approval,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    trading_terms_id: str,
    *,
    client: AuthenticatedClient,
    body: TradingTermsUpdate,
    tubebe_approval: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> TradingTerms | None:
    """Change your trading terms for a buyer (supplier only; emits trading_terms.updated)

     Applies to orders placed afterwards, and to automatic acceptances still pending. Orders already
    placed keep their payment terms.

    Args:
        trading_terms_id (str):
        tubebe_approval (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (TradingTermsUpdate): Change one or more terms; null clears an optional term.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TradingTerms
    """

    return sync_detailed(
        trading_terms_id=trading_terms_id,
        client=client,
        body=body,
        tubebe_approval=tubebe_approval,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    trading_terms_id: str,
    *,
    client: AuthenticatedClient,
    body: TradingTermsUpdate,
    tubebe_approval: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[TradingTerms]:
    """Change your trading terms for a buyer (supplier only; emits trading_terms.updated)

     Applies to orders placed afterwards, and to automatic acceptances still pending. Orders already
    placed keep their payment terms.

    Args:
        trading_terms_id (str):
        tubebe_approval (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (TradingTermsUpdate): Change one or more terms; null clears an optional term.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TradingTerms]
    """

    kwargs = _get_kwargs(
        trading_terms_id=trading_terms_id,
        body=body,
        tubebe_approval=tubebe_approval,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trading_terms_id: str,
    *,
    client: AuthenticatedClient,
    body: TradingTermsUpdate,
    tubebe_approval: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> TradingTerms | None:
    """Change your trading terms for a buyer (supplier only; emits trading_terms.updated)

     Applies to orders placed afterwards, and to automatic acceptances still pending. Orders already
    placed keep their payment terms.

    Args:
        trading_terms_id (str):
        tubebe_approval (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (TradingTermsUpdate): Change one or more terms; null clears an optional term.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TradingTerms
    """

    return (
        await asyncio_detailed(
            trading_terms_id=trading_terms_id,
            client=client,
            body=body,
            tubebe_approval=tubebe_approval,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
