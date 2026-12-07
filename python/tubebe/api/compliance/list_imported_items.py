# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.imported_item_list import ImportedItemList
from ...models.imported_item_status import (
    ImportedItemStatus,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ImportedItemStatus | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/e-invoicing/imported-items",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ImportedItemList | None:
    if response.status_code == 200:
        response_200 = ImportedItemList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ImportedItemList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ImportedItemStatus | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ImportedItemList]:
    """The customs import lines KRA holds for you (KRA eTIMS)

     Synced from KRA (OSCU /selectImportItemList) every 30 minutes for your issuing OSCU solution.
    Approve each line to one of your products, or cancel it. On the sandbox a simulated solution is
    answered by Tubebe's simulated KRA (synthetic lines).

    Args:
        status (ImportedItemStatus | Unset): Tubebe's status. Clients must tolerate unknown
            values. `pending`: waiting for your decision. `sending`: decided, being
            sent to KRA (an unknown outcome is sent again with the same request, never changed).
            `approved`, `cancelled`: KRA
            accepted the decision. `failed`: KRA refused it (see failure; Tubebe's operators follow
            up).
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ImportedItemList]
    """

    kwargs = _get_kwargs(
        status=status,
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
    status: ImportedItemStatus | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ImportedItemList | None:
    """The customs import lines KRA holds for you (KRA eTIMS)

     Synced from KRA (OSCU /selectImportItemList) every 30 minutes for your issuing OSCU solution.
    Approve each line to one of your products, or cancel it. On the sandbox a simulated solution is
    answered by Tubebe's simulated KRA (synthetic lines).

    Args:
        status (ImportedItemStatus | Unset): Tubebe's status. Clients must tolerate unknown
            values. `pending`: waiting for your decision. `sending`: decided, being
            sent to KRA (an unknown outcome is sent again with the same request, never changed).
            `approved`, `cancelled`: KRA
            accepted the decision. `failed`: KRA refused it (see failure; Tubebe's operators follow
            up).
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ImportedItemList
    """

    return sync_detailed(
        client=client,
        status=status,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ImportedItemStatus | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ImportedItemList]:
    """The customs import lines KRA holds for you (KRA eTIMS)

     Synced from KRA (OSCU /selectImportItemList) every 30 minutes for your issuing OSCU solution.
    Approve each line to one of your products, or cancel it. On the sandbox a simulated solution is
    answered by Tubebe's simulated KRA (synthetic lines).

    Args:
        status (ImportedItemStatus | Unset): Tubebe's status. Clients must tolerate unknown
            values. `pending`: waiting for your decision. `sending`: decided, being
            sent to KRA (an unknown outcome is sent again with the same request, never changed).
            `approved`, `cancelled`: KRA
            accepted the decision. `failed`: KRA refused it (see failure; Tubebe's operators follow
            up).
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ImportedItemList]
    """

    kwargs = _get_kwargs(
        status=status,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ImportedItemStatus | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ImportedItemList | None:
    """The customs import lines KRA holds for you (KRA eTIMS)

     Synced from KRA (OSCU /selectImportItemList) every 30 minutes for your issuing OSCU solution.
    Approve each line to one of your products, or cancel it. On the sandbox a simulated solution is
    answered by Tubebe's simulated KRA (synthetic lines).

    Args:
        status (ImportedItemStatus | Unset): Tubebe's status. Clients must tolerate unknown
            values. `pending`: waiting for your decision. `sending`: decided, being
            sent to KRA (an unknown outcome is sent again with the same request, never changed).
            `approved`, `cancelled`: KRA
            accepted the decision. `failed`: KRA refused it (see failure; Tubebe's operators follow
            up).
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ImportedItemList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
