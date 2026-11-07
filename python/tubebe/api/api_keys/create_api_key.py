# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_key_create import ApiKeyCreate
from ...models.api_key_issued import ApiKeyIssued
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ApiKeyCreate,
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
        "url": "/api-keys",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiKeyIssued | None:
    if response.status_code == 201:
        response_201 = ApiKeyIssued.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiKeyIssued]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ApiKeyCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ApiKeyIssued]:
    """Issue an API key for one role's work (administrators)

     A key (an OAuth client of realm tubebe-keys) that does the work of one role: the role's scopes that
    your plan includes and a key can carry, never an administrator's own (people, keys, webhooks,
    usage). The answer carries the secret once; Tubebe never stores it. Only a person signed in to
    Tubebe ID with people:write (the administrator), within 15 minutes of signing in (401
    fresh_sign_in_required otherwise: sign in again). At most 10 live keys (409 key_limit_reached) and
    20 new keys a day (429 secret_set_limit_reached) per organisation. Where keys cannot be made
    (outside the sandbox today) 503 not_configured.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ApiKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiKeyIssued]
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
    body: ApiKeyCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ApiKeyIssued | None:
    """Issue an API key for one role's work (administrators)

     A key (an OAuth client of realm tubebe-keys) that does the work of one role: the role's scopes that
    your plan includes and a key can carry, never an administrator's own (people, keys, webhooks,
    usage). The answer carries the secret once; Tubebe never stores it. Only a person signed in to
    Tubebe ID with people:write (the administrator), within 15 minutes of signing in (401
    fresh_sign_in_required otherwise: sign in again). At most 10 live keys (409 key_limit_reached) and
    20 new keys a day (429 secret_set_limit_reached) per organisation. Where keys cannot be made
    (outside the sandbox today) 503 not_configured.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ApiKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiKeyIssued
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
    body: ApiKeyCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ApiKeyIssued]:
    """Issue an API key for one role's work (administrators)

     A key (an OAuth client of realm tubebe-keys) that does the work of one role: the role's scopes that
    your plan includes and a key can carry, never an administrator's own (people, keys, webhooks,
    usage). The answer carries the secret once; Tubebe never stores it. Only a person signed in to
    Tubebe ID with people:write (the administrator), within 15 minutes of signing in (401
    fresh_sign_in_required otherwise: sign in again). At most 10 live keys (409 key_limit_reached) and
    20 new keys a day (429 secret_set_limit_reached) per organisation. Where keys cannot be made
    (outside the sandbox today) 503 not_configured.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ApiKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiKeyIssued]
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
    body: ApiKeyCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ApiKeyIssued | None:
    """Issue an API key for one role's work (administrators)

     A key (an OAuth client of realm tubebe-keys) that does the work of one role: the role's scopes that
    your plan includes and a key can carry, never an administrator's own (people, keys, webhooks,
    usage). The answer carries the secret once; Tubebe never stores it. Only a person signed in to
    Tubebe ID with people:write (the administrator), within 15 minutes of signing in (401
    fresh_sign_in_required otherwise: sign in again). At most 10 live keys (409 key_limit_reached) and
    20 new keys a day (429 secret_set_limit_reached) per organisation. Where keys cannot be made
    (outside the sandbox today) 503 not_configured.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ApiKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiKeyIssued
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
