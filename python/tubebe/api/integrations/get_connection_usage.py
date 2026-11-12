# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.connection_usage import ConnectionUsage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    month: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["month"] = month

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/connection-usage",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConnectionUsage | None:
    if response.status_code == 200:
        response_200 = ConnectionUsage.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConnectionUsage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionUsage]:
    """What your connected systems used in a month, and your connection allowance

     For one month (East Africa Time): how many connections your plan includes and how many are in use;
    and for each connection the calls its connector made, the part of them not billed as API calls, the
    documents it synced and what failed, its open exceptions, when it first and last synced a document,
    and the trading partners named on those documents. Technical activity is shown apart from billable
    usage. While connect_usage_estimates is on for your organisation (off in both environments) it also
    carries `estimate`: the month's estimated Connect charge, priced only by the price version in force
    (status unavailable, with no amount, when none is); while connect_spending_caps is on,
    `spending_cap` for the current month. What you are billed is in your billing documents, and your
    meters are in GET /usage/summary. While connector_kit_enabled is off for your organisation (sandbox
    on, production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        month (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionUsage]
    """

    kwargs = _get_kwargs(
        month=month,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionUsage | None:
    """What your connected systems used in a month, and your connection allowance

     For one month (East Africa Time): how many connections your plan includes and how many are in use;
    and for each connection the calls its connector made, the part of them not billed as API calls, the
    documents it synced and what failed, its open exceptions, when it first and last synced a document,
    and the trading partners named on those documents. Technical activity is shown apart from billable
    usage. While connect_usage_estimates is on for your organisation (off in both environments) it also
    carries `estimate`: the month's estimated Connect charge, priced only by the price version in force
    (status unavailable, with no amount, when none is); while connect_spending_caps is on,
    `spending_cap` for the current month. What you are billed is in your billing documents, and your
    meters are in GET /usage/summary. While connector_kit_enabled is off for your organisation (sandbox
    on, production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        month (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionUsage
    """

    return sync_detailed(
        client=client,
        month=month,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionUsage]:
    """What your connected systems used in a month, and your connection allowance

     For one month (East Africa Time): how many connections your plan includes and how many are in use;
    and for each connection the calls its connector made, the part of them not billed as API calls, the
    documents it synced and what failed, its open exceptions, when it first and last synced a document,
    and the trading partners named on those documents. Technical activity is shown apart from billable
    usage. While connect_usage_estimates is on for your organisation (off in both environments) it also
    carries `estimate`: the month's estimated Connect charge, priced only by the price version in force
    (status unavailable, with no amount, when none is); while connect_spending_caps is on,
    `spending_cap` for the current month. What you are billed is in your billing documents, and your
    meters are in GET /usage/summary. While connector_kit_enabled is off for your organisation (sandbox
    on, production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        month (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionUsage]
    """

    kwargs = _get_kwargs(
        month=month,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    month: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionUsage | None:
    """What your connected systems used in a month, and your connection allowance

     For one month (East Africa Time): how many connections your plan includes and how many are in use;
    and for each connection the calls its connector made, the part of them not billed as API calls, the
    documents it synced and what failed, its open exceptions, when it first and last synced a document,
    and the trading partners named on those documents. Technical activity is shown apart from billable
    usage. While connect_usage_estimates is on for your organisation (off in both environments) it also
    carries `estimate`: the month's estimated Connect charge, priced only by the price version in force
    (status unavailable, with no amount, when none is); while connect_spending_caps is on,
    `spending_cap` for the current month. What you are billed is in your billing documents, and your
    meters are in GET /usage/summary. While connector_kit_enabled is off for your organisation (sandbox
    on, production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        month (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionUsage
    """

    return (
        await asyncio_detailed(
            client=client,
            month=month,
            tubebe_version=tubebe_version,
        )
    ).parsed
