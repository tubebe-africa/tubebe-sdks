# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_key import ApiKey
from ...types import UNSET, Response, Unset


def _get_kwargs(
    key_id: str,
    *,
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
        "url": "/api-keys/{key_id}/revoke".format(
            key_id=quote(str(key_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiKey | None:
    if response.status_code == 200:
        response_200 = ApiKey.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiKey]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    key_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ApiKey]:
    """Revoke an API key (administrators)

     The key is refused from the moment the revocation commits (401 key_revoked) and its client is
    disabled, so it gets no new token. Only an active or expiring key can be revoked (409
    key_not_active). Only a person signed in to Tubebe ID with people:write (the administrator).

    Args:
        key_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiKey]
    """

    kwargs = _get_kwargs(
        key_id=key_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    key_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ApiKey | None:
    """Revoke an API key (administrators)

     The key is refused from the moment the revocation commits (401 key_revoked) and its client is
    disabled, so it gets no new token. Only an active or expiring key can be revoked (409
    key_not_active). Only a person signed in to Tubebe ID with people:write (the administrator).

    Args:
        key_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiKey
    """

    return sync_detailed(
        key_id=key_id,
        client=client,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    key_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ApiKey]:
    """Revoke an API key (administrators)

     The key is refused from the moment the revocation commits (401 key_revoked) and its client is
    disabled, so it gets no new token. Only an active or expiring key can be revoked (409
    key_not_active). Only a person signed in to Tubebe ID with people:write (the administrator).

    Args:
        key_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiKey]
    """

    kwargs = _get_kwargs(
        key_id=key_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    key_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ApiKey | None:
    """Revoke an API key (administrators)

     The key is refused from the moment the revocation commits (401 key_revoked) and its client is
    disabled, so it gets no new token. Only an active or expiring key can be revoked (409
    key_not_active). Only a person signed in to Tubebe ID with people:write (the administrator).

    Args:
        key_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiKey
    """

    return (
        await asyncio_detailed(
            key_id=key_id,
            client=client,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
