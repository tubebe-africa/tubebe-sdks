# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.inventory_authorization import InventoryAuthorization
from ...models.inventory_authorization_revoke import InventoryAuthorizationRevoke
from ...types import UNSET, Response, Unset


def _get_kwargs(
    authorization_id: str,
    *,
    body: InventoryAuthorizationRevoke | Unset = UNSET,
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
        "url": "/inventory/authorizations/{authorization_id}/revoke".format(
            authorization_id=quote(str(authorization_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> InventoryAuthorization | None:
    if response.status_code == 200:
        response_200 = InventoryAuthorization.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[InventoryAuthorization]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    authorization_id: str,
    *,
    client: AuthenticatedClient,
    body: InventoryAuthorizationRevoke | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[InventoryAuthorization]:
    """End a supplier's access at once (grantor only; emits inventory_authorization.revoked)

    Args:
        authorization_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InventoryAuthorizationRevoke | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InventoryAuthorization]
    """

    kwargs = _get_kwargs(
        authorization_id=authorization_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    authorization_id: str,
    *,
    client: AuthenticatedClient,
    body: InventoryAuthorizationRevoke | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> InventoryAuthorization | None:
    """End a supplier's access at once (grantor only; emits inventory_authorization.revoked)

    Args:
        authorization_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InventoryAuthorizationRevoke | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InventoryAuthorization
    """

    return sync_detailed(
        authorization_id=authorization_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    authorization_id: str,
    *,
    client: AuthenticatedClient,
    body: InventoryAuthorizationRevoke | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[InventoryAuthorization]:
    """End a supplier's access at once (grantor only; emits inventory_authorization.revoked)

    Args:
        authorization_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InventoryAuthorizationRevoke | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InventoryAuthorization]
    """

    kwargs = _get_kwargs(
        authorization_id=authorization_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    authorization_id: str,
    *,
    client: AuthenticatedClient,
    body: InventoryAuthorizationRevoke | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> InventoryAuthorization | None:
    """End a supplier's access at once (grantor only; emits inventory_authorization.revoked)

    Args:
        authorization_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InventoryAuthorizationRevoke | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InventoryAuthorization
    """

    return (
        await asyncio_detailed(
            authorization_id=authorization_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
