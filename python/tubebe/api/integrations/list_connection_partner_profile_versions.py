# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.connection_partner_profile_list import ConnectionPartnerProfileList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    connection_id: str,
    *,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/connections/{connection_id}/partner-profile/versions".format(
            connection_id=quote(str(connection_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConnectionPartnerProfileList | None:
    if response.status_code == 200:
        response_200 = ConnectionPartnerProfileList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConnectionPartnerProfileList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionPartnerProfileList]:
    """Every version of a connection's partner profile, newest first

     Each version with who saved it, why and when; no version is ever changed or deleted. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionPartnerProfileList]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionPartnerProfileList | None:
    """Every version of a connection's partner profile, newest first

     Each version with who saved it, why and when; no version is ever changed or deleted. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionPartnerProfileList
    """

    return sync_detailed(
        connection_id=connection_id,
        client=client,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionPartnerProfileList]:
    """Every version of a connection's partner profile, newest first

     Each version with who saved it, why and when; no version is ever changed or deleted. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionPartnerProfileList]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionPartnerProfileList | None:
    """Every version of a connection's partner profile, newest first

     Each version with who saved it, why and when; no version is ever changed or deleted. While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionPartnerProfileList
    """

    return (
        await asyncio_detailed(
            connection_id=connection_id,
            client=client,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
