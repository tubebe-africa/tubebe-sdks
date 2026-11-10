# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.terms_requirements import TermsRequirements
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
        "url": "/terms/required",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> TermsRequirements | None:
    if response.status_code == 200:
        response_200 = TermsRequirements.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[TermsRequirements]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[TermsRequirements]:
    """The terms a person accepts to use Tubebe now (no bearer token; the invitation page)

     The documents the Workspace's invitation page shows before the person accepts an invitation
    (agreement register gap G-b): the Tubebe User Terms and the Acceptable Use Policy with their texts,
    and the privacy notice by its version and path, each behind its flag. Empty while the flags are off.
    POST /invitations/accept names each one in acceptances.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TermsRequirements]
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
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> TermsRequirements | None:
    """The terms a person accepts to use Tubebe now (no bearer token; the invitation page)

     The documents the Workspace's invitation page shows before the person accepts an invitation
    (agreement register gap G-b): the Tubebe User Terms and the Acceptable Use Policy with their texts,
    and the privacy notice by its version and path, each behind its flag. Empty while the flags are off.
    POST /invitations/accept names each one in acceptances.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TermsRequirements
    """

    return sync_detailed(
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[TermsRequirements]:
    """The terms a person accepts to use Tubebe now (no bearer token; the invitation page)

     The documents the Workspace's invitation page shows before the person accepts an invitation
    (agreement register gap G-b): the Tubebe User Terms and the Acceptable Use Policy with their texts,
    and the privacy notice by its version and path, each behind its flag. Empty while the flags are off.
    POST /invitations/accept names each one in acceptances.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TermsRequirements]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> TermsRequirements | None:
    """The terms a person accepts to use Tubebe now (no bearer token; the invitation page)

     The documents the Workspace's invitation page shows before the person accepts an invitation
    (agreement register gap G-b): the Tubebe User Terms and the Acceptable Use Policy with their texts,
    and the privacy notice by its version and path, each behind its flag. Empty while the flags are off.
    POST /invitations/accept names each one in acceptances.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TermsRequirements
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
