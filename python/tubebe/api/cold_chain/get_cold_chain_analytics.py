# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cold_chain_analytics import ColdChainAnalytics
from ...models.get_cold_chain_analytics_group_by import (
    GetColdChainAnalyticsGroupBy,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    group_by: GetColdChainAnalyticsGroupBy | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_group_by: str | Unset = UNSET
    if not isinstance(group_by, Unset):
        json_group_by = group_by

    params["group_by"] = json_group_by

    json_from_: str | Unset = UNSET
    if not isinstance(from_, Unset):
        json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to: str | Unset = UNSET
    if not isinstance(to, Unset):
        json_to = to.isoformat()
    params["to"] = json_to

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cold-chain/analytics",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ColdChainAnalytics | None:
    if response.status_code == 200:
        response_200 = ColdChainAnalytics.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ColdChainAnalytics]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    group_by: GetColdChainAnalyticsGroupBy | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ColdChainAnalytics]:
    """Cold-chain analytics of your own records: time in range, MKT, excursions by consignment, lane,
    carrier, pack house, custodian or day

    Args:
        group_by (GetColdChainAnalyticsGroupBy | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ColdChainAnalytics]
    """

    kwargs = _get_kwargs(
        group_by=group_by,
        from_=from_,
        to=to,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    group_by: GetColdChainAnalyticsGroupBy | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ColdChainAnalytics | None:
    """Cold-chain analytics of your own records: time in range, MKT, excursions by consignment, lane,
    carrier, pack house, custodian or day

    Args:
        group_by (GetColdChainAnalyticsGroupBy | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ColdChainAnalytics
    """

    return sync_detailed(
        client=client,
        group_by=group_by,
        from_=from_,
        to=to,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    group_by: GetColdChainAnalyticsGroupBy | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ColdChainAnalytics]:
    """Cold-chain analytics of your own records: time in range, MKT, excursions by consignment, lane,
    carrier, pack house, custodian or day

    Args:
        group_by (GetColdChainAnalyticsGroupBy | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ColdChainAnalytics]
    """

    kwargs = _get_kwargs(
        group_by=group_by,
        from_=from_,
        to=to,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    group_by: GetColdChainAnalyticsGroupBy | Unset = UNSET,
    from_: datetime.datetime | Unset = UNSET,
    to: datetime.datetime | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ColdChainAnalytics | None:
    """Cold-chain analytics of your own records: time in range, MKT, excursions by consignment, lane,
    carrier, pack house, custodian or day

    Args:
        group_by (GetColdChainAnalyticsGroupBy | Unset):
        from_ (datetime.datetime | Unset):
        to (datetime.datetime | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ColdChainAnalytics
    """

    return (
        await asyncio_detailed(
            client=client,
            group_by=group_by,
            from_=from_,
            to=to,
            tubebe_version=tubebe_version,
        )
    ).parsed
