# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.entitlements import Entitlements
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/entitlements",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Entitlements | None:
    if response.status_code == 200:
        response_200 = Entitlements.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Entitlements]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[Entitlements]:
    """What your organisation's contract entitles it to

     Plan, account state, capabilities (products), the API scopes they unlock, every workspace area with
    what unlocks it, and allowances. The same entitlements govern the API and the workspace (roadmap
    7.1). The response header Tubebe-Effective-Scopes lists the calling key's scopes that the contract
    entitles.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Entitlements]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Entitlements | None:
    """What your organisation's contract entitles it to

     Plan, account state, capabilities (products), the API scopes they unlock, every workspace area with
    what unlocks it, and allowances. The same entitlements govern the API and the workspace (roadmap
    7.1). The response header Tubebe-Effective-Scopes lists the calling key's scopes that the contract
    entitles.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Entitlements
    """

    return sync_detailed(
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[Entitlements]:
    """What your organisation's contract entitles it to

     Plan, account state, capabilities (products), the API scopes they unlock, every workspace area with
    what unlocks it, and allowances. The same entitlements govern the API and the workspace (roadmap
    7.1). The response header Tubebe-Effective-Scopes lists the calling key's scopes that the contract
    entitles.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Entitlements]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Entitlements | None:
    """What your organisation's contract entitles it to

     Plan, account state, capabilities (products), the API scopes they unlock, every workspace area with
    what unlocks it, and allowances. The same entitlements govern the API and the workspace (roadmap
    7.1). The response header Tubebe-Effective-Scopes lists the calling key's scopes that the contract
    entitles.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Entitlements
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
