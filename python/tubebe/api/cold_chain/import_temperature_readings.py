# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.reading_batch import ReadingBatch
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    *,
    body: File,
    device_id: str | Unset = UNSET,
    timezone: str | Unset = UNSET,
    columns: str | Unset = UNSET,
    consignment_id: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["device_id"] = device_id

    params["timezone"] = timezone

    params["columns"] = columns

    params["consignment_id"] = consignment_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/temperature-readings/imports",
        "params": params,
    }

    _kwargs["content"] = body.payload
    headers["Content-Type"] = "text/csv"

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
    client: AuthenticatedClient,
    body: File,
    device_id: str | Unset = UNSET,
    timezone: str | Unset = UNSET,
    columns: str | Unset = UNSET,
    consignment_id: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ReadingBatch]:
    """Import a USB or Bluetooth logger’s CSV export (the column mapping is in the developer docs, Cold
    chain CSV)

    Args:
        device_id (str | Unset):
        timezone (str | Unset):
        columns (str | Unset):
        consignment_id (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ReadingBatch]
    """

    kwargs = _get_kwargs(
        body=body,
        device_id=device_id,
        timezone=timezone,
        columns=columns,
        consignment_id=consignment_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: File,
    device_id: str | Unset = UNSET,
    timezone: str | Unset = UNSET,
    columns: str | Unset = UNSET,
    consignment_id: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ReadingBatch | None:
    """Import a USB or Bluetooth logger’s CSV export (the column mapping is in the developer docs, Cold
    chain CSV)

    Args:
        device_id (str | Unset):
        timezone (str | Unset):
        columns (str | Unset):
        consignment_id (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ReadingBatch
    """

    return sync_detailed(
        client=client,
        body=body,
        device_id=device_id,
        timezone=timezone,
        columns=columns,
        consignment_id=consignment_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: File,
    device_id: str | Unset = UNSET,
    timezone: str | Unset = UNSET,
    columns: str | Unset = UNSET,
    consignment_id: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ReadingBatch]:
    """Import a USB or Bluetooth logger’s CSV export (the column mapping is in the developer docs, Cold
    chain CSV)

    Args:
        device_id (str | Unset):
        timezone (str | Unset):
        columns (str | Unset):
        consignment_id (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ReadingBatch]
    """

    kwargs = _get_kwargs(
        body=body,
        device_id=device_id,
        timezone=timezone,
        columns=columns,
        consignment_id=consignment_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: File,
    device_id: str | Unset = UNSET,
    timezone: str | Unset = UNSET,
    columns: str | Unset = UNSET,
    consignment_id: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ReadingBatch | None:
    """Import a USB or Bluetooth logger’s CSV export (the column mapping is in the developer docs, Cold
    chain CSV)

    Args:
        device_id (str | Unset):
        timezone (str | Unset):
        columns (str | Unset):
        consignment_id (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (File):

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
            device_id=device_id,
            timezone=timezone,
            columns=columns,
            consignment_id=consignment_id,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
