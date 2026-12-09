# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_integrity_event_list import DeviceIntegrityEventList
from ...models.list_device_integrity_events_status import (
    ListDeviceIntegrityEventsStatus,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    device_id: str,
    *,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    status: ListDeviceIntegrityEventsStatus | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/devices/{device_id}/integrity-events".format(
            device_id=quote(str(device_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeviceIntegrityEventList | None:
    if response.status_code == 200:
        response_200 = DeviceIntegrityEventList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DeviceIntegrityEventList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    device_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    status: ListDeviceIntegrityEventsStatus | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[DeviceIntegrityEventList]:
    """What the device's stream revealed: sequence gaps and resets, refused signatures, overdue calibration

    Args:
        device_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        status (ListDeviceIntegrityEventsStatus | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceIntegrityEventList]
    """

    kwargs = _get_kwargs(
        device_id=device_id,
        limit=limit,
        cursor=cursor,
        status=status,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    device_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    status: ListDeviceIntegrityEventsStatus | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> DeviceIntegrityEventList | None:
    """What the device's stream revealed: sequence gaps and resets, refused signatures, overdue calibration

    Args:
        device_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        status (ListDeviceIntegrityEventsStatus | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceIntegrityEventList
    """

    return sync_detailed(
        device_id=device_id,
        client=client,
        limit=limit,
        cursor=cursor,
        status=status,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    device_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    status: ListDeviceIntegrityEventsStatus | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[DeviceIntegrityEventList]:
    """What the device's stream revealed: sequence gaps and resets, refused signatures, overdue calibration

    Args:
        device_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        status (ListDeviceIntegrityEventsStatus | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceIntegrityEventList]
    """

    kwargs = _get_kwargs(
        device_id=device_id,
        limit=limit,
        cursor=cursor,
        status=status,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    status: ListDeviceIntegrityEventsStatus | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> DeviceIntegrityEventList | None:
    """What the device's stream revealed: sequence gaps and resets, refused signatures, overdue calibration

    Args:
        device_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        status (ListDeviceIntegrityEventsStatus | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceIntegrityEventList
    """

    return (
        await asyncio_detailed(
            device_id=device_id,
            client=client,
            limit=limit,
            cursor=cursor,
            status=status,
            tubebe_version=tubebe_version,
        )
    ).parsed
