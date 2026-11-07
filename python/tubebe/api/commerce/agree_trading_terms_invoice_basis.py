# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.trading_terms import TradingTerms
from ...types import UNSET, Response, Unset


def _get_kwargs(
    trading_terms_id: str,
    *,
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
        "url": "/trading-terms/{trading_terms_id}/agree-invoice-basis".format(
            trading_terms_id=quote(str(trading_terms_id), safe=""),
        ),
    }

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
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[TradingTerms]:
    """Agree to the supplier's invoice-on-acceptance terms (buyer only; emits trading_terms.updated)

     DS-284: accepted quantities are invoiceable only where invoice on acceptance is explicitly agreed.
    The buyer of active terms with invoice_basis accepted agrees here; orders it places from then on are
    invoiced on their accepted quantity (Order.invoice_basis accepted), orders already placed keep their
    basis. Agreeing again answers with the terms as they are. 403 not_permitted for anyone but the
    buyer; 409 nothing_to_agree when the terms invoice on the delivered quantity; 409 invalid_state when
    they have ended. Refused to AI agent credentials.

    Args:
        trading_terms_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TradingTerms]
    """

    kwargs = _get_kwargs(
        trading_terms_id=trading_terms_id,
        idempotency_key=idempotency_key,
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
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> TradingTerms | None:
    """Agree to the supplier's invoice-on-acceptance terms (buyer only; emits trading_terms.updated)

     DS-284: accepted quantities are invoiceable only where invoice on acceptance is explicitly agreed.
    The buyer of active terms with invoice_basis accepted agrees here; orders it places from then on are
    invoiced on their accepted quantity (Order.invoice_basis accepted), orders already placed keep their
    basis. Agreeing again answers with the terms as they are. 403 not_permitted for anyone but the
    buyer; 409 nothing_to_agree when the terms invoice on the delivered quantity; 409 invalid_state when
    they have ended. Refused to AI agent credentials.

    Args:
        trading_terms_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TradingTerms
    """

    return sync_detailed(
        trading_terms_id=trading_terms_id,
        client=client,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    trading_terms_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[TradingTerms]:
    """Agree to the supplier's invoice-on-acceptance terms (buyer only; emits trading_terms.updated)

     DS-284: accepted quantities are invoiceable only where invoice on acceptance is explicitly agreed.
    The buyer of active terms with invoice_basis accepted agrees here; orders it places from then on are
    invoiced on their accepted quantity (Order.invoice_basis accepted), orders already placed keep their
    basis. Agreeing again answers with the terms as they are. 403 not_permitted for anyone but the
    buyer; 409 nothing_to_agree when the terms invoice on the delivered quantity; 409 invalid_state when
    they have ended. Refused to AI agent credentials.

    Args:
        trading_terms_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TradingTerms]
    """

    kwargs = _get_kwargs(
        trading_terms_id=trading_terms_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trading_terms_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> TradingTerms | None:
    """Agree to the supplier's invoice-on-acceptance terms (buyer only; emits trading_terms.updated)

     DS-284: accepted quantities are invoiceable only where invoice on acceptance is explicitly agreed.
    The buyer of active terms with invoice_basis accepted agrees here; orders it places from then on are
    invoiced on their accepted quantity (Order.invoice_basis accepted), orders already placed keep their
    basis. Agreeing again answers with the terms as they are. 403 not_permitted for anyone but the
    buyer; 409 nothing_to_agree when the terms invoice on the delivered quantity; 409 invalid_state when
    they have ended. Refused to AI agent credentials.

    Args:
        trading_terms_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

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
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
