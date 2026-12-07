# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.staff_access_event_list import StaffAccessEventList
from ...types import UNSET, Response, Unset


def _get_kwargs(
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
        "url": "/consent/staff-access-events",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StaffAccessEventList | None:
    if response.status_code == 200:
        response_200 = StaffAccessEventList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[StaffAccessEventList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StaffAccessEventList]:
    """When Tubebe staff revealed your organisation's personal data, newest first (journey gap F63)

     Each time a Tubebe operator revealed C3 data about your organisation in Tubebe's operations console
    (your request to join the network, its request for information, your partner application or a claim
    of it), by the operator's role only (never their name), with what was revealed (field names, never
    values) and the reason and ticket the operator gave. Reveals made before your request or application
    was linked to your organisation show once it is linked. People only. Behind
    staff_reveal_records_enabled: off for your organisation, 404.

    Args:
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StaffAccessEventList]
    """

    kwargs = _get_kwargs(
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
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StaffAccessEventList | None:
    """When Tubebe staff revealed your organisation's personal data, newest first (journey gap F63)

     Each time a Tubebe operator revealed C3 data about your organisation in Tubebe's operations console
    (your request to join the network, its request for information, your partner application or a claim
    of it), by the operator's role only (never their name), with what was revealed (field names, never
    values) and the reason and ticket the operator gave. Reveals made before your request or application
    was linked to your organisation show once it is linked. People only. Behind
    staff_reveal_records_enabled: off for your organisation, 404.

    Args:
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StaffAccessEventList
    """

    return sync_detailed(
        client=client,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StaffAccessEventList]:
    """When Tubebe staff revealed your organisation's personal data, newest first (journey gap F63)

     Each time a Tubebe operator revealed C3 data about your organisation in Tubebe's operations console
    (your request to join the network, its request for information, your partner application or a claim
    of it), by the operator's role only (never their name), with what was revealed (field names, never
    values) and the reason and ticket the operator gave. Reveals made before your request or application
    was linked to your organisation show once it is linked. People only. Behind
    staff_reveal_records_enabled: off for your organisation, 404.

    Args:
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StaffAccessEventList]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StaffAccessEventList | None:
    """When Tubebe staff revealed your organisation's personal data, newest first (journey gap F63)

     Each time a Tubebe operator revealed C3 data about your organisation in Tubebe's operations console
    (your request to join the network, its request for information, your partner application or a claim
    of it), by the operator's role only (never their name), with what was revealed (field names, never
    values) and the reason and ticket the operator gave. Reveals made before your request or application
    was linked to your organisation show once it is linked. People only. Behind
    staff_reveal_records_enabled: off for your organisation, 404.

    Args:
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StaffAccessEventList
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
