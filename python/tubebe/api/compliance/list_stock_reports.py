# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stock_report_list import StockReportList
from ...models.stock_report_status import StockReportStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: StockReportStatus | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/e-invoicing/stock-reports",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StockReportList | None:
    if response.status_code == 200:
        response_200 = StockReportList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[StockReportList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: StockReportStatus | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockReportList]:
    """Your inventory movements as reported to KRA eTIMS (stock movements), oldest first

     Tubebe reports each inventory movement of an organisation with an issuing OSCU solution to KRA as a
    stock movement, then the item's remaining quantity. A movement that cannot be reported as it is (an
    outlet with no KRA branch, a product without its eTIMS item code, a service) is listed as skipped
    with the reason; nothing is guessed. Read-only. The sandbox answers through KRA's sandbox or the
    simulated twin; production has stock reporting off.

    Args:
        status (StockReportStatus | Unset): pending: numbered and waiting to be sent; sending:
            sent, KRA's answer not yet received (resent with the same bytes, never renumbered);
            accepted: KRA answered 000; failed: KRA refused it (see failure); skipped: not reported
            (see skip_reason; it took no stock number).
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockReportList]
    """

    kwargs = _get_kwargs(
        status=status,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    status: StockReportStatus | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockReportList | None:
    """Your inventory movements as reported to KRA eTIMS (stock movements), oldest first

     Tubebe reports each inventory movement of an organisation with an issuing OSCU solution to KRA as a
    stock movement, then the item's remaining quantity. A movement that cannot be reported as it is (an
    outlet with no KRA branch, a product without its eTIMS item code, a service) is listed as skipped
    with the reason; nothing is guessed. Read-only. The sandbox answers through KRA's sandbox or the
    simulated twin; production has stock reporting off.

    Args:
        status (StockReportStatus | Unset): pending: numbered and waiting to be sent; sending:
            sent, KRA's answer not yet received (resent with the same bytes, never renumbered);
            accepted: KRA answered 000; failed: KRA refused it (see failure); skipped: not reported
            (see skip_reason; it took no stock number).
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockReportList
    """

    return sync_detailed(
        client=client,
        status=status,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: StockReportStatus | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockReportList]:
    """Your inventory movements as reported to KRA eTIMS (stock movements), oldest first

     Tubebe reports each inventory movement of an organisation with an issuing OSCU solution to KRA as a
    stock movement, then the item's remaining quantity. A movement that cannot be reported as it is (an
    outlet with no KRA branch, a product without its eTIMS item code, a service) is listed as skipped
    with the reason; nothing is guessed. Read-only. The sandbox answers through KRA's sandbox or the
    simulated twin; production has stock reporting off.

    Args:
        status (StockReportStatus | Unset): pending: numbered and waiting to be sent; sending:
            sent, KRA's answer not yet received (resent with the same bytes, never renumbered);
            accepted: KRA answered 000; failed: KRA refused it (see failure); skipped: not reported
            (see skip_reason; it took no stock number).
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockReportList]
    """

    kwargs = _get_kwargs(
        status=status,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: StockReportStatus | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockReportList | None:
    """Your inventory movements as reported to KRA eTIMS (stock movements), oldest first

     Tubebe reports each inventory movement of an organisation with an issuing OSCU solution to KRA as a
    stock movement, then the item's remaining quantity. A movement that cannot be reported as it is (an
    outlet with no KRA branch, a product without its eTIMS item code, a service) is listed as skipped
    with the reason; nothing is guessed. Read-only. The sandbox answers through KRA's sandbox or the
    simulated twin; production has stock reporting off.

    Args:
        status (StockReportStatus | Unset): pending: numbered and waiting to be sent; sending:
            sent, KRA's answer not yet received (resent with the same bytes, never renumbered);
            accepted: KRA answered 000; failed: KRA refused it (see failure); skipped: not reported
            (see skip_reason; it took no stock number).
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockReportList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
