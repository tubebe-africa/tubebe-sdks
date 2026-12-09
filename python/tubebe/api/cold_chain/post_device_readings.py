# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_readings_type_0 import DeviceReadingsType0
from ...models.reading import Reading
from ...models.reading_batch import ReadingBatch
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DeviceReadingsType0 | Reading,
    tubebe_device_key: str,
    tubebe_device_signature: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Tubebe-Device-Key"] = tubebe_device_key

    if not isinstance(tubebe_device_signature, Unset):
        headers["Tubebe-Device-Signature"] = tubebe_device_signature

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/device-readings",
    }

    if isinstance(body, DeviceReadingsType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ReadingBatch | None:
    if response.status_code == 201:
        response_201 = ReadingBatch.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ReadingBatch]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DeviceReadingsType0 | Reading,
    tubebe_device_key: str,
    tubebe_device_signature: str | Unset = UNSET,
) -> Response[ReadingBatch]:
    """Stream readings from a logger or gateway (device key; one reading or up to 500)

     Authenticated by the device key, not an OAuth token. Idempotent per device and time (and sequence):
    a re-sent reading is counted as a duplicate. Excursions are checked as each reading arrives; a
    reading after a silent period closes the device-silent alert. Each key has its own rate limit (429
    with Retry-After). While cold_chain_enabled is off for the key’s organisation this answers 404 as an
    unknown path.

    Args:
        tubebe_device_key (str):
        tubebe_device_signature (str | Unset):
        body (DeviceReadingsType0 | Reading): One reading, or {"readings": [...]} (up to 500). A
            gateway key names the device by device_id or serial.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ReadingBatch]
    """

    kwargs = _get_kwargs(
        body=body,
        tubebe_device_key=tubebe_device_key,
        tubebe_device_signature=tubebe_device_signature,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: DeviceReadingsType0 | Reading,
    tubebe_device_key: str,
    tubebe_device_signature: str | Unset = UNSET,
) -> ReadingBatch | None:
    """Stream readings from a logger or gateway (device key; one reading or up to 500)

     Authenticated by the device key, not an OAuth token. Idempotent per device and time (and sequence):
    a re-sent reading is counted as a duplicate. Excursions are checked as each reading arrives; a
    reading after a silent period closes the device-silent alert. Each key has its own rate limit (429
    with Retry-After). While cold_chain_enabled is off for the key’s organisation this answers 404 as an
    unknown path.

    Args:
        tubebe_device_key (str):
        tubebe_device_signature (str | Unset):
        body (DeviceReadingsType0 | Reading): One reading, or {"readings": [...]} (up to 500). A
            gateway key names the device by device_id or serial.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ReadingBatch
    """

    return sync_detailed(
        client=client,
        body=body,
        tubebe_device_key=tubebe_device_key,
        tubebe_device_signature=tubebe_device_signature,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DeviceReadingsType0 | Reading,
    tubebe_device_key: str,
    tubebe_device_signature: str | Unset = UNSET,
) -> Response[ReadingBatch]:
    """Stream readings from a logger or gateway (device key; one reading or up to 500)

     Authenticated by the device key, not an OAuth token. Idempotent per device and time (and sequence):
    a re-sent reading is counted as a duplicate. Excursions are checked as each reading arrives; a
    reading after a silent period closes the device-silent alert. Each key has its own rate limit (429
    with Retry-After). While cold_chain_enabled is off for the key’s organisation this answers 404 as an
    unknown path.

    Args:
        tubebe_device_key (str):
        tubebe_device_signature (str | Unset):
        body (DeviceReadingsType0 | Reading): One reading, or {"readings": [...]} (up to 500). A
            gateway key names the device by device_id or serial.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ReadingBatch]
    """

    kwargs = _get_kwargs(
        body=body,
        tubebe_device_key=tubebe_device_key,
        tubebe_device_signature=tubebe_device_signature,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: DeviceReadingsType0 | Reading,
    tubebe_device_key: str,
    tubebe_device_signature: str | Unset = UNSET,
) -> ReadingBatch | None:
    """Stream readings from a logger or gateway (device key; one reading or up to 500)

     Authenticated by the device key, not an OAuth token. Idempotent per device and time (and sequence):
    a re-sent reading is counted as a duplicate. Excursions are checked as each reading arrives; a
    reading after a silent period closes the device-silent alert. Each key has its own rate limit (429
    with Retry-After). While cold_chain_enabled is off for the key’s organisation this answers 404 as an
    unknown path.

    Args:
        tubebe_device_key (str):
        tubebe_device_signature (str | Unset):
        body (DeviceReadingsType0 | Reading): One reading, or {"readings": [...]} (up to 500). A
            gateway key names the device by device_id or serial.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ReadingBatch
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_device_key=tubebe_device_key,
            tubebe_device_signature=tubebe_device_signature,
        )
    ).parsed
