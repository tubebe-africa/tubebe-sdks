# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.serial_pool import SerialPool
from ...models.serial_pool_create import SerialPoolCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SerialPoolCreate,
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
        "url": "/serial-pools",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SerialPool | None:
    if response.status_code == 201:
        response_201 = SerialPool.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: SerialPoolCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[SerialPool]:
    """Issue random serials for one of your products, a production order and a line (emits
    serial_pool.issued)

     Up to 10,000 serials per pool, random and inactive until commissioned. The first pool for a GTIN
    registers it to your organisation for serialisation; a GTIN another organisation serialises is
    refused with 409 gtin_registered_elsewhere.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SerialPoolCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SerialPool]
    """

    kwargs = _get_kwargs(
        body=body,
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
    body: SerialPoolCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> SerialPool | None:
    """Issue random serials for one of your products, a production order and a line (emits
    serial_pool.issued)

     Up to 10,000 serials per pool, random and inactive until commissioned. The first pool for a GTIN
    registers it to your organisation for serialisation; a GTIN another organisation serialises is
    refused with 409 gtin_registered_elsewhere.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SerialPoolCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SerialPool
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SerialPoolCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[SerialPool]:
    """Issue random serials for one of your products, a production order and a line (emits
    serial_pool.issued)

     Up to 10,000 serials per pool, random and inactive until commissioned. The first pool for a GTIN
    registers it to your organisation for serialisation; a GTIN another organisation serialises is
    refused with 409 gtin_registered_elsewhere.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SerialPoolCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SerialPool]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SerialPoolCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> SerialPool | None:
    """Issue random serials for one of your products, a production order and a line (emits
    serial_pool.issued)

     Up to 10,000 serials per pool, random and inactive until commissioned. The first pool for a GTIN
    registers it to your organisation for serialisation; a GTIN another organisation serialises is
    refused with 409 gtin_registered_elsewhere.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SerialPoolCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SerialPool
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
