# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.handling_unit_2 import HandlingUnit2
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sscc: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/handling-units/{sscc}".format(
            sscc=quote(str(sscc), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HandlingUnit2 | None:
    if response.status_code == 200:
        response_200 = HandlingUnit2.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HandlingUnit2]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sscc: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[HandlingUnit2]:
    """What an SSCC holds now, down to its serials, with their lots and totals

    Args:
        sscc (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HandlingUnit2]
    """

    kwargs = _get_kwargs(
        sscc=sscc,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sscc: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> HandlingUnit2 | None:
    """What an SSCC holds now, down to its serials, with their lots and totals

    Args:
        sscc (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HandlingUnit2
    """

    return sync_detailed(
        sscc=sscc,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    sscc: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[HandlingUnit2]:
    """What an SSCC holds now, down to its serials, with their lots and totals

    Args:
        sscc (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HandlingUnit2]
    """

    kwargs = _get_kwargs(
        sscc=sscc,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sscc: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> HandlingUnit2 | None:
    """What an SSCC holds now, down to its serials, with their lots and totals

    Args:
        sscc (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HandlingUnit2
    """

    return (
        await asyncio_detailed(
            sscc=sscc,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
