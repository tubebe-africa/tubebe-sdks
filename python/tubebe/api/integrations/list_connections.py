# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.connection_list import ConnectionList
from ...models.list_connections_status import (
    ListConnectionsStatus,
)
from ...models.list_connections_system_type import (
    ListConnectionsSystemType,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListConnectionsStatus | Unset = UNSET,
    system_type: ListConnectionsSystemType | Unset = UNSET,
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

    json_system_type: str | Unset = UNSET
    if not isinstance(system_type, Unset):
        json_system_type = system_type

    params["system_type"] = json_system_type

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/connections",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConnectionList | None:
    if response.status_code == 200:
        response_200 = ConnectionList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConnectionList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListConnectionsStatus | Unset = UNSET,
    system_type: ListConnectionsSystemType | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionList]:
    """Your connections to external systems

     Each connection that names a partner listing (`partner_listing_id`) carries that listing's
    `certificate`, resolved live, while `certificate_verification_enabled` is on for your organisation
    (sandbox on, production off); without it the field is absent. While connector_kit_enabled is off for
    your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        status (ListConnectionsStatus | Unset):
        system_type (ListConnectionsSystemType | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionList]
    """

    kwargs = _get_kwargs(
        status=status,
        system_type=system_type,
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
    status: ListConnectionsStatus | Unset = UNSET,
    system_type: ListConnectionsSystemType | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionList | None:
    """Your connections to external systems

     Each connection that names a partner listing (`partner_listing_id`) carries that listing's
    `certificate`, resolved live, while `certificate_verification_enabled` is on for your organisation
    (sandbox on, production off); without it the field is absent. While connector_kit_enabled is off for
    your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        status (ListConnectionsStatus | Unset):
        system_type (ListConnectionsSystemType | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionList
    """

    return sync_detailed(
        client=client,
        status=status,
        system_type=system_type,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListConnectionsStatus | Unset = UNSET,
    system_type: ListConnectionsSystemType | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionList]:
    """Your connections to external systems

     Each connection that names a partner listing (`partner_listing_id`) carries that listing's
    `certificate`, resolved live, while `certificate_verification_enabled` is on for your organisation
    (sandbox on, production off); without it the field is absent. While connector_kit_enabled is off for
    your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        status (ListConnectionsStatus | Unset):
        system_type (ListConnectionsSystemType | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionList]
    """

    kwargs = _get_kwargs(
        status=status,
        system_type=system_type,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListConnectionsStatus | Unset = UNSET,
    system_type: ListConnectionsSystemType | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionList | None:
    """Your connections to external systems

     Each connection that names a partner listing (`partner_listing_id`) carries that listing's
    `certificate`, resolved live, while `certificate_verification_enabled` is on for your organisation
    (sandbox on, production off); without it the field is absent. While connector_kit_enabled is off for
    your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        status (ListConnectionsStatus | Unset):
        system_type (ListConnectionsSystemType | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            system_type=system_type,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
