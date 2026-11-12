# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.connection_spending_cap import ConnectionSpendingCap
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
        "url": "/connection-spending-cap",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConnectionSpendingCap | None:
    if response.status_code == 200:
        response_200 = ConnectionSpendingCap.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConnectionSpendingCap]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionSpendingCap]:
    """Your monthly Connect spending cap, where you stand against it, and its history

     The cap in force, the estimated API-call charge of the month so far, the state (none, ok, warning at
    80% or more, reached at 100% or more, unknown when no estimate can be made), whether new connector
    writes are held, what the cap does in words, and every version with who set it. While
    connect_spending_caps is off for your organisation (off in both environments) this operation answers
    404 exactly as an unknown path (text, not a problem).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionSpendingCap]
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
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionSpendingCap | None:
    """Your monthly Connect spending cap, where you stand against it, and its history

     The cap in force, the estimated API-call charge of the month so far, the state (none, ok, warning at
    80% or more, reached at 100% or more, unknown when no estimate can be made), whether new connector
    writes are held, what the cap does in words, and every version with who set it. While
    connect_spending_caps is off for your organisation (off in both environments) this operation answers
    404 exactly as an unknown path (text, not a problem).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionSpendingCap
    """

    return sync_detailed(
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionSpendingCap]:
    """Your monthly Connect spending cap, where you stand against it, and its history

     The cap in force, the estimated API-call charge of the month so far, the state (none, ok, warning at
    80% or more, reached at 100% or more, unknown when no estimate can be made), whether new connector
    writes are held, what the cap does in words, and every version with who set it. While
    connect_spending_caps is off for your organisation (off in both environments) this operation answers
    404 exactly as an unknown path (text, not a problem).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionSpendingCap]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionSpendingCap | None:
    """Your monthly Connect spending cap, where you stand against it, and its history

     The cap in force, the estimated API-call charge of the month so far, the state (none, ok, warning at
    80% or more, reached at 100% or more, unknown when no estimate can be made), whether new connector
    writes are held, what the cap does in words, and every version with who set it. While
    connect_spending_caps is off for your organisation (off in both environments) this operation answers
    404 exactly as an unknown path (text, not a problem).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionSpendingCap
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
