# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_signing_key import DeviceSigningKey
from ...models.device_signing_key_create import DeviceSigningKeyCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    device_id: str,
    *,
    body: DeviceSigningKeyCreate,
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
        "url": "/devices/{device_id}/signing-keys".format(
            device_id=quote(str(device_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeviceSigningKey | None:
    if response.status_code == 201:
        response_201 = DeviceSigningKey.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DeviceSigningKey]:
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
    body: DeviceSigningKeyCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[DeviceSigningKey]:
    """Register an Ed25519 public key the device signs its readings with (people only)

     The first key makes the device require signed readings: the stream must carry Tubebe-Device-
    Signature, and the batch API and CSV import refuse its readings (409
    device_requires_signed_readings). A second key is a rotation: the earlier active keys stop 7 days
    after the new key's not_before (or at their own expiry, if sooner).

    Args:
        device_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeviceSigningKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceSigningKey]
    """

    kwargs = _get_kwargs(
        device_id=device_id,
        body=body,
        idempotency_key=idempotency_key,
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
    body: DeviceSigningKeyCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> DeviceSigningKey | None:
    """Register an Ed25519 public key the device signs its readings with (people only)

     The first key makes the device require signed readings: the stream must carry Tubebe-Device-
    Signature, and the batch API and CSV import refuse its readings (409
    device_requires_signed_readings). A second key is a rotation: the earlier active keys stop 7 days
    after the new key's not_before (or at their own expiry, if sooner).

    Args:
        device_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeviceSigningKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceSigningKey
    """

    return sync_detailed(
        device_id=device_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    device_id: str,
    *,
    client: AuthenticatedClient,
    body: DeviceSigningKeyCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[DeviceSigningKey]:
    """Register an Ed25519 public key the device signs its readings with (people only)

     The first key makes the device require signed readings: the stream must carry Tubebe-Device-
    Signature, and the batch API and CSV import refuse its readings (409
    device_requires_signed_readings). A second key is a rotation: the earlier active keys stop 7 days
    after the new key's not_before (or at their own expiry, if sooner).

    Args:
        device_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeviceSigningKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeviceSigningKey]
    """

    kwargs = _get_kwargs(
        device_id=device_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    device_id: str,
    *,
    client: AuthenticatedClient,
    body: DeviceSigningKeyCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> DeviceSigningKey | None:
    """Register an Ed25519 public key the device signs its readings with (people only)

     The first key makes the device require signed readings: the stream must carry Tubebe-Device-
    Signature, and the batch API and CSV import refuse its readings (409
    device_requires_signed_readings). A second key is a rotation: the earlier active keys stop 7 days
    after the new key's not_before (or at their own expiry, if sooner).

    Args:
        device_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (DeviceSigningKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeviceSigningKey
    """

    return (
        await asyncio_detailed(
            device_id=device_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
