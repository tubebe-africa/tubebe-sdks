# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_lot_genealogy_direction import (
    GetLotGenealogyDirection,
)
from ...models.lot_genealogy import LotGenealogy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    lot_id: str,
    *,
    direction: GetLotGenealogyDirection | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction

    params["direction"] = json_direction

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/lots/{lot_id}/genealogy".format(
            lot_id=quote(str(lot_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> LotGenealogy | None:
    if response.status_code == 200:
        response_200 = LotGenealogy.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[LotGenealogy]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    lot_id: str,
    *,
    client: AuthenticatedClient,
    direction: GetLotGenealogyDirection | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[LotGenealogy]:
    """A lot’s genealogy: upstream to its origins, or downstream to the lots and consignments made from it

    Args:
        lot_id (str):
        direction (GetLotGenealogyDirection | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LotGenealogy]
    """

    kwargs = _get_kwargs(
        lot_id=lot_id,
        direction=direction,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    lot_id: str,
    *,
    client: AuthenticatedClient,
    direction: GetLotGenealogyDirection | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> LotGenealogy | None:
    """A lot’s genealogy: upstream to its origins, or downstream to the lots and consignments made from it

    Args:
        lot_id (str):
        direction (GetLotGenealogyDirection | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LotGenealogy
    """

    return sync_detailed(
        lot_id=lot_id,
        client=client,
        direction=direction,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    lot_id: str,
    *,
    client: AuthenticatedClient,
    direction: GetLotGenealogyDirection | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[LotGenealogy]:
    """A lot’s genealogy: upstream to its origins, or downstream to the lots and consignments made from it

    Args:
        lot_id (str):
        direction (GetLotGenealogyDirection | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LotGenealogy]
    """

    kwargs = _get_kwargs(
        lot_id=lot_id,
        direction=direction,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    lot_id: str,
    *,
    client: AuthenticatedClient,
    direction: GetLotGenealogyDirection | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> LotGenealogy | None:
    """A lot’s genealogy: upstream to its origins, or downstream to the lots and consignments made from it

    Args:
        lot_id (str):
        direction (GetLotGenealogyDirection | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LotGenealogy
    """

    return (
        await asyncio_detailed(
            lot_id=lot_id,
            client=client,
            direction=direction,
            tubebe_version=tubebe_version,
        )
    ).parsed
