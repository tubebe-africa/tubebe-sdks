# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.origin import Origin
from ...models.origin_input import OriginInput
from ...types import UNSET, Response, Unset


def _get_kwargs(
    origin_id: str,
    *,
    body: OriginInput,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/origins/{origin_id}".format(
            origin_id=quote(str(origin_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Origin | None:
    if response.status_code == 200:
        response_200 = Origin.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Origin]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    origin_id: str,
    *,
    client: AuthenticatedClient,
    body: OriginInput,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Origin]:
    """Change an origin, or record or withdraw an individual producer’s agreement to show their GGN

    Args:
        origin_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (OriginInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Origin]
    """

    kwargs = _get_kwargs(
        origin_id=origin_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    origin_id: str,
    *,
    client: AuthenticatedClient,
    body: OriginInput,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Origin | None:
    """Change an origin, or record or withdraw an individual producer’s agreement to show their GGN

    Args:
        origin_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (OriginInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Origin
    """

    return sync_detailed(
        origin_id=origin_id,
        client=client,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    origin_id: str,
    *,
    client: AuthenticatedClient,
    body: OriginInput,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Origin]:
    """Change an origin, or record or withdraw an individual producer’s agreement to show their GGN

    Args:
        origin_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (OriginInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Origin]
    """

    kwargs = _get_kwargs(
        origin_id=origin_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    origin_id: str,
    *,
    client: AuthenticatedClient,
    body: OriginInput,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Origin | None:
    """Change an origin, or record or withdraw an individual producer’s agreement to show their GGN

    Args:
        origin_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (OriginInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Origin
    """

    return (
        await asyncio_detailed(
            origin_id=origin_id,
            client=client,
            body=body,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
