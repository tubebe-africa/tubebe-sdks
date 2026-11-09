# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.connection import Connection
from ...models.connection_update import ConnectionUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    connection_id: str,
    *,
    body: ConnectionUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/connections/{connection_id}".format(
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Connection | None:
    if response.status_code == 200:
        response_200 = Connection.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Connection]:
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
    body: ConnectionUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Connection]:
    """Rename, pause or resume a connection, record its last sync, or set or clear its partner listing or
    credential reference

     While connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionUpdate): Rename it, pause or resume it, record its last sync (last_sync_at
            and last_sync_status together), set or clear (null) its partner listing, or set or clear
            (null) its credential reference. A disabled connection is never changed (409
            invalid_state).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Connection]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        body=body,
        if_match=if_match,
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
    body: ConnectionUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Connection | None:
    """Rename, pause or resume a connection, record its last sync, or set or clear its partner listing or
    credential reference

     While connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionUpdate): Rename it, pause or resume it, record its last sync (last_sync_at
            and last_sync_status together), set or clear (null) its partner listing, or set or clear
            (null) its credential reference. A disabled connection is never changed (409
            invalid_state).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Connection
    """

    return sync_detailed(
        connection_id=connection_id,
        client=client,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    body: ConnectionUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Connection]:
    """Rename, pause or resume a connection, record its last sync, or set or clear its partner listing or
    credential reference

     While connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionUpdate): Rename it, pause or resume it, record its last sync (last_sync_at
            and last_sync_status together), set or clear (null) its partner listing, or set or clear
            (null) its credential reference. A disabled connection is never changed (409
            invalid_state).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Connection]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    body: ConnectionUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Connection | None:
    """Rename, pause or resume a connection, record its last sync, or set or clear its partner listing or
    credential reference

     While connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionUpdate): Rename it, pause or resume it, record its last sync (last_sync_at
            and last_sync_status together), set or clear (null) its partner listing, or set or clear
            (null) its credential reference. A disabled connection is never changed (409
            invalid_state).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Connection
    """

    return (
        await asyncio_detailed(
            connection_id=connection_id,
            client=client,
            body=body,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
