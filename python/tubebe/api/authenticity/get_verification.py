# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.verification import Verification
from ...types import UNSET, Response, Unset


def _get_kwargs(
    verification_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/verifications/{verification_id}".format(
            verification_id=quote(str(verification_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Verification | None:
    if response.status_code == 200:
        response_200 = Verification.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Verification]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    verification_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[Verification]:
    """A verification (verifier or brand owner)

    Args:
        verification_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Verification]
    """

    kwargs = _get_kwargs(
        verification_id=verification_id,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    verification_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Verification | None:
    """A verification (verifier or brand owner)

    Args:
        verification_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Verification
    """

    return sync_detailed(
        verification_id=verification_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    verification_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[Verification]:
    """A verification (verifier or brand owner)

    Args:
        verification_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Verification]
    """

    kwargs = _get_kwargs(
        verification_id=verification_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    verification_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Verification | None:
    """A verification (verifier or brand owner)

    Args:
        verification_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Verification
    """

    return (
        await asyncio_detailed(
            verification_id=verification_id,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
