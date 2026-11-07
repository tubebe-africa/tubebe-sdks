# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_serial_pool_serials_state import (
    ListSerialPoolSerialsState,
)
from ...models.serial_list import SerialList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    serial_pool_id: str,
    *,
    state: ListSerialPoolSerialsState | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state

    params["state"] = json_state

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/serial-pools/{serial_pool_id}/serials".format(
            serial_pool_id=quote(str(serial_pool_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SerialList | None:
    if response.status_code == 200:
        response_200 = SerialList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SerialList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    serial_pool_id: str,
    *,
    client: AuthenticatedClient,
    state: ListSerialPoolSerialsState | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[SerialList]:
    """The serials of a pool, with their Digital Link URIs, for printing

    Args:
        serial_pool_id (str):
        state (ListSerialPoolSerialsState | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SerialList]
    """

    kwargs = _get_kwargs(
        serial_pool_id=serial_pool_id,
        state=state,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    serial_pool_id: str,
    *,
    client: AuthenticatedClient,
    state: ListSerialPoolSerialsState | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> SerialList | None:
    """The serials of a pool, with their Digital Link URIs, for printing

    Args:
        serial_pool_id (str):
        state (ListSerialPoolSerialsState | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SerialList
    """

    return sync_detailed(
        serial_pool_id=serial_pool_id,
        client=client,
        state=state,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    serial_pool_id: str,
    *,
    client: AuthenticatedClient,
    state: ListSerialPoolSerialsState | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[SerialList]:
    """The serials of a pool, with their Digital Link URIs, for printing

    Args:
        serial_pool_id (str):
        state (ListSerialPoolSerialsState | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SerialList]
    """

    kwargs = _get_kwargs(
        serial_pool_id=serial_pool_id,
        state=state,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    serial_pool_id: str,
    *,
    client: AuthenticatedClient,
    state: ListSerialPoolSerialsState | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> SerialList | None:
    """The serials of a pool, with their Digital Link URIs, for printing

    Args:
        serial_pool_id (str):
        state (ListSerialPoolSerialsState | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SerialList
    """

    return (
        await asyncio_detailed(
            serial_pool_id=serial_pool_id,
            client=client,
            state=state,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
