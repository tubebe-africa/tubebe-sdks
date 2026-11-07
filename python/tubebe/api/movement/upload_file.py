# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stored_file import StoredFile
from ...models.upload_file_purpose import UploadFilePurpose
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    *,
    body: File | Unset = UNSET,
    purpose: UploadFilePurpose,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_purpose: str = purpose
    params["purpose"] = json_purpose

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/files",
        "params": params,
    }

    if isinstance(body, File):
        _kwargs["content"] = body.payload
        headers["Content-Type"] = "image/jpeg"
    if isinstance(body, File):
        _kwargs["content"] = body.payload
        headers["Content-Type"] = "image/png"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StoredFile | None:
    if response.status_code == 201:
        response_201 = StoredFile.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[StoredFile]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: File | Unset = UNSET,
    purpose: UploadFilePurpose,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StoredFile]:
    """Upload a delivery photo or signature (JPEG or PNG, at most 2 MiB) before citing it in POST
    /deliveries. Re-encoded on arrival (metadata dropped) and encrypted before storage

     While your account is suspended you may still upload evidence as long as you carry a shipment that
    was already on the road when the suspension took effect (see POST /deliveries); otherwise 403
    account_suspended. A terminated account is refused (403 account_terminated).

    Args:
        purpose (UploadFilePurpose):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (File):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StoredFile]
    """

    kwargs = _get_kwargs(
        body=body,
        purpose=purpose,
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
    body: File | Unset = UNSET,
    purpose: UploadFilePurpose,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StoredFile | None:
    """Upload a delivery photo or signature (JPEG or PNG, at most 2 MiB) before citing it in POST
    /deliveries. Re-encoded on arrival (metadata dropped) and encrypted before storage

     While your account is suspended you may still upload evidence as long as you carry a shipment that
    was already on the road when the suspension took effect (see POST /deliveries); otherwise 403
    account_suspended. A terminated account is refused (403 account_terminated).

    Args:
        purpose (UploadFilePurpose):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (File):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StoredFile
    """

    return sync_detailed(
        client=client,
        body=body,
        purpose=purpose,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: File | Unset = UNSET,
    purpose: UploadFilePurpose,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StoredFile]:
    """Upload a delivery photo or signature (JPEG or PNG, at most 2 MiB) before citing it in POST
    /deliveries. Re-encoded on arrival (metadata dropped) and encrypted before storage

     While your account is suspended you may still upload evidence as long as you carry a shipment that
    was already on the road when the suspension took effect (see POST /deliveries); otherwise 403
    account_suspended. A terminated account is refused (403 account_terminated).

    Args:
        purpose (UploadFilePurpose):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (File):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StoredFile]
    """

    kwargs = _get_kwargs(
        body=body,
        purpose=purpose,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: File | Unset = UNSET,
    purpose: UploadFilePurpose,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StoredFile | None:
    """Upload a delivery photo or signature (JPEG or PNG, at most 2 MiB) before citing it in POST
    /deliveries. Re-encoded on arrival (metadata dropped) and encrypted before storage

     While your account is suspended you may still upload evidence as long as you carry a shipment that
    was already on the road when the suspension took effect (see POST /deliveries); otherwise 403
    account_suspended. A terminated account is refused (403 account_terminated).

    Args:
        purpose (UploadFilePurpose):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (File):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StoredFile
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            purpose=purpose,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
