# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.serial_pool import SerialPool
from ...models.serial_pool_close import SerialPoolClose
from ...types import UNSET, Response, Unset


def _get_kwargs(
    serial_pool_id: str,
    *,
    body: SerialPoolClose,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/serial-pools/{serial_pool_id}/close".format(
            serial_pool_id=quote(str(serial_pool_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SerialPool | None:
    if response.status_code == 200:
        response_200 = SerialPool.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SerialPool]:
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
    body: SerialPoolClose,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[SerialPool]:
    """Close a pool, voiding the serials never commissioned (emits serial_pool.closed)

    Args:
        serial_pool_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SerialPoolClose):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SerialPool]
    """

    kwargs = _get_kwargs(
        serial_pool_id=serial_pool_id,
        body=body,
        idempotency_key=idempotency_key,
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
    body: SerialPoolClose,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> SerialPool | None:
    """Close a pool, voiding the serials never commissioned (emits serial_pool.closed)

    Args:
        serial_pool_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SerialPoolClose):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SerialPool
    """

    return sync_detailed(
        serial_pool_id=serial_pool_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    serial_pool_id: str,
    *,
    client: AuthenticatedClient,
    body: SerialPoolClose,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[SerialPool]:
    """Close a pool, voiding the serials never commissioned (emits serial_pool.closed)

    Args:
        serial_pool_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SerialPoolClose):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SerialPool]
    """

    kwargs = _get_kwargs(
        serial_pool_id=serial_pool_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    serial_pool_id: str,
    *,
    client: AuthenticatedClient,
    body: SerialPoolClose,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> SerialPool | None:
    """Close a pool, voiding the serials never commissioned (emits serial_pool.closed)

    Args:
        serial_pool_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SerialPoolClose):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SerialPool
    """

    return (
        await asyncio_detailed(
            serial_pool_id=serial_pool_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
