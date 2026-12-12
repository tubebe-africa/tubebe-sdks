# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.etims_item_list import EtimsItemList
from ...models.list_etims_items_registered import (
    ListEtimsItemsRegistered,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    registered: ListEtimsItemsRegistered | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_registered: str | Unset = UNSET
    if not isinstance(registered, Unset):
        json_registered = registered

    params["registered"] = json_registered

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/e-invoicing/items",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EtimsItemList | None:
    if response.status_code == 200:
        response_200 = EtimsItemList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EtimsItemList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    registered: ListEtimsItemsRegistered | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EtimsItemList]:
    """Your products with their eTIMS item registration

     Every product of yours in ID order, with its eTIMS item code, KRA item class, packaging and quantity
    units and tax class, whether it is registered, the recorded registration with KRA's answer, and, for
    one not registered yet, what it lacks before it can be (blockers). Filter with registered=true or
    false.

    Args:
        registered (ListEtimsItemsRegistered | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EtimsItemList]
    """

    kwargs = _get_kwargs(
        registered=registered,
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
    registered: ListEtimsItemsRegistered | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EtimsItemList | None:
    """Your products with their eTIMS item registration

     Every product of yours in ID order, with its eTIMS item code, KRA item class, packaging and quantity
    units and tax class, whether it is registered, the recorded registration with KRA's answer, and, for
    one not registered yet, what it lacks before it can be (blockers). Filter with registered=true or
    false.

    Args:
        registered (ListEtimsItemsRegistered | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EtimsItemList
    """

    return sync_detailed(
        client=client,
        registered=registered,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    registered: ListEtimsItemsRegistered | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EtimsItemList]:
    """Your products with their eTIMS item registration

     Every product of yours in ID order, with its eTIMS item code, KRA item class, packaging and quantity
    units and tax class, whether it is registered, the recorded registration with KRA's answer, and, for
    one not registered yet, what it lacks before it can be (blockers). Filter with registered=true or
    false.

    Args:
        registered (ListEtimsItemsRegistered | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EtimsItemList]
    """

    kwargs = _get_kwargs(
        registered=registered,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    registered: ListEtimsItemsRegistered | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EtimsItemList | None:
    """Your products with their eTIMS item registration

     Every product of yours in ID order, with its eTIMS item code, KRA item class, packaging and quantity
    units and tax class, whether it is registered, the recorded registration with KRA's answer, and, for
    one not registered yet, what it lacks before it can be (blockers). Filter with registered=true or
    false.

    Args:
        registered (ListEtimsItemsRegistered | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EtimsItemList
    """

    return (
        await asyncio_detailed(
            client=client,
            registered=registered,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
