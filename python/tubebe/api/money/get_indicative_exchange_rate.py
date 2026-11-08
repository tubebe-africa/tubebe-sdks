# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.indicative_exchange_rate import IndicativeExchangeRate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    currency: str,
    *,
    date: datetime.date | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_date: str | Unset = UNSET
    if not isinstance(date, Unset):
        json_date = date.isoformat()
    params["date"] = json_date

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/indicative-exchange-rates/{currency}".format(
            currency=quote(str(currency), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> IndicativeExchangeRate | None:
    if response.status_code == 200:
        response_200 = IndicativeExchangeRate.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[IndicativeExchangeRate]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    currency: str,
    *,
    client: AuthenticatedClient,
    date: datetime.date | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[IndicativeExchangeRate]:
    """The indicative Central Bank of Kenya rate of a currency on a day

     International trade terms (international_trade_terms_enabled; off: 403 mode_disabled). The Central
    Bank of Kenya's mean rate (KES per per_units units of the currency) from Tubebe's stored daily
    table: the newest published on or before `date` (today in Nairobi when omitted), at most 7 days
    older, else 404. It is labelled "indicative": not the rate of any order or invoice (those carry
    their own exchange_rate and exchange_rate_date), never stored on a trade and never used to convert
    an amount. Tubebe's own billing stays KES. The sandbox holds sample values (sample true), not CBK's
    published figures.

    Args:
        currency (str):
        date (datetime.date | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IndicativeExchangeRate]
    """

    kwargs = _get_kwargs(
        currency=currency,
        date=date,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    currency: str,
    *,
    client: AuthenticatedClient,
    date: datetime.date | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> IndicativeExchangeRate | None:
    """The indicative Central Bank of Kenya rate of a currency on a day

     International trade terms (international_trade_terms_enabled; off: 403 mode_disabled). The Central
    Bank of Kenya's mean rate (KES per per_units units of the currency) from Tubebe's stored daily
    table: the newest published on or before `date` (today in Nairobi when omitted), at most 7 days
    older, else 404. It is labelled "indicative": not the rate of any order or invoice (those carry
    their own exchange_rate and exchange_rate_date), never stored on a trade and never used to convert
    an amount. Tubebe's own billing stays KES. The sandbox holds sample values (sample true), not CBK's
    published figures.

    Args:
        currency (str):
        date (datetime.date | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IndicativeExchangeRate
    """

    return sync_detailed(
        currency=currency,
        client=client,
        date=date,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    currency: str,
    *,
    client: AuthenticatedClient,
    date: datetime.date | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[IndicativeExchangeRate]:
    """The indicative Central Bank of Kenya rate of a currency on a day

     International trade terms (international_trade_terms_enabled; off: 403 mode_disabled). The Central
    Bank of Kenya's mean rate (KES per per_units units of the currency) from Tubebe's stored daily
    table: the newest published on or before `date` (today in Nairobi when omitted), at most 7 days
    older, else 404. It is labelled "indicative": not the rate of any order or invoice (those carry
    their own exchange_rate and exchange_rate_date), never stored on a trade and never used to convert
    an amount. Tubebe's own billing stays KES. The sandbox holds sample values (sample true), not CBK's
    published figures.

    Args:
        currency (str):
        date (datetime.date | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IndicativeExchangeRate]
    """

    kwargs = _get_kwargs(
        currency=currency,
        date=date,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    currency: str,
    *,
    client: AuthenticatedClient,
    date: datetime.date | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> IndicativeExchangeRate | None:
    """The indicative Central Bank of Kenya rate of a currency on a day

     International trade terms (international_trade_terms_enabled; off: 403 mode_disabled). The Central
    Bank of Kenya's mean rate (KES per per_units units of the currency) from Tubebe's stored daily
    table: the newest published on or before `date` (today in Nairobi when omitted), at most 7 days
    older, else 404. It is labelled "indicative": not the rate of any order or invoice (those carry
    their own exchange_rate and exchange_rate_date), never stored on a trade and never used to convert
    an amount. Tubebe's own billing stays KES. The sandbox holds sample values (sample true), not CBK's
    published figures.

    Args:
        currency (str):
        date (datetime.date | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IndicativeExchangeRate
    """

    return (
        await asyncio_detailed(
            currency=currency,
            client=client,
            date=date,
            tubebe_version=tubebe_version,
        )
    ).parsed
