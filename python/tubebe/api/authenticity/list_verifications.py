# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_verifications_role import (
    ListVerificationsRole,
)
from ...models.verification_list import VerificationList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    role: ListVerificationsRole | Unset = "verifier",
    gtin: str | Unset = UNSET,
    serial: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_role: str | Unset = UNSET
    if not isinstance(role, Unset):
        json_role = role

    params["role"] = json_role

    params["gtin"] = gtin

    params["serial"] = serial

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/verifications",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> VerificationList | None:
    if response.status_code == 200:
        response_200 = VerificationList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[VerificationList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    role: ListVerificationsRole | Unset = "verifier",
    gtin: str | Unset = UNSET,
    serial: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[VerificationList]:
    """Your verifications, or (role brand) the verifications of your serials

    Args:
        role (ListVerificationsRole | Unset):  Default: 'verifier'.
        gtin (str | Unset):
        serial (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VerificationList]
    """

    kwargs = _get_kwargs(
        role=role,
        gtin=gtin,
        serial=serial,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    role: ListVerificationsRole | Unset = "verifier",
    gtin: str | Unset = UNSET,
    serial: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> VerificationList | None:
    """Your verifications, or (role brand) the verifications of your serials

    Args:
        role (ListVerificationsRole | Unset):  Default: 'verifier'.
        gtin (str | Unset):
        serial (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VerificationList
    """

    return sync_detailed(
        client=client,
        role=role,
        gtin=gtin,
        serial=serial,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    role: ListVerificationsRole | Unset = "verifier",
    gtin: str | Unset = UNSET,
    serial: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[VerificationList]:
    """Your verifications, or (role brand) the verifications of your serials

    Args:
        role (ListVerificationsRole | Unset):  Default: 'verifier'.
        gtin (str | Unset):
        serial (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[VerificationList]
    """

    kwargs = _get_kwargs(
        role=role,
        gtin=gtin,
        serial=serial,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    role: ListVerificationsRole | Unset = "verifier",
    gtin: str | Unset = UNSET,
    serial: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> VerificationList | None:
    """Your verifications, or (role brand) the verifications of your serials

    Args:
        role (ListVerificationsRole | Unset):  Default: 'verifier'.
        gtin (str | Unset):
        serial (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        VerificationList
    """

    return (
        await asyncio_detailed(
            client=client,
            role=role,
            gtin=gtin,
            serial=serial,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
