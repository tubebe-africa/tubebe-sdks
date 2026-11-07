# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.member_context import MemberContext
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    if not isinstance(x_tubebe_organization, Unset):
        headers["X-Tubebe-Organization"] = x_tubebe_organization

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/people/me",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> MemberContext | None:
    if response.status_code == 200:
        response_200 = MemberContext.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[MemberContext]:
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
    x_tubebe_organization: str | Unset = UNSET,
) -> Response[MemberContext]:
    """Your own membership, roles and what you may do now (people only)

     For a person signed in to Tubebe ID (the Workspace): their membership of the organisation, their
    roles (DS-215) and the effective scopes (the token's scopes within the roles and the organisation's
    contract). Machine clients have no membership (403 person_required). With X-Tubebe-Organization, the
    membership of the selected organisation (DS-225). recipient says whether the organisation is itself
    a registered recipient of shared data, and of which kind (DS-231: a finance partner, insurer,
    regulator or auditor sees its own menu and dashboard).

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemberContext]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
        x_tubebe_organization=x_tubebe_organization,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> MemberContext | None:
    """Your own membership, roles and what you may do now (people only)

     For a person signed in to Tubebe ID (the Workspace): their membership of the organisation, their
    roles (DS-215) and the effective scopes (the token's scopes within the roles and the organisation's
    contract). Machine clients have no membership (403 person_required). With X-Tubebe-Organization, the
    membership of the selected organisation (DS-225). recipient says whether the organisation is itself
    a registered recipient of shared data, and of which kind (DS-231: a finance partner, insurer,
    regulator or auditor sees its own menu and dashboard).

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemberContext
    """

    return sync_detailed(
        client=client,
        tubebe_version=tubebe_version,
        x_tubebe_organization=x_tubebe_organization,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> Response[MemberContext]:
    """Your own membership, roles and what you may do now (people only)

     For a person signed in to Tubebe ID (the Workspace): their membership of the organisation, their
    roles (DS-215) and the effective scopes (the token's scopes within the roles and the organisation's
    contract). Machine clients have no membership (403 person_required). With X-Tubebe-Organization, the
    membership of the selected organisation (DS-225). recipient says whether the organisation is itself
    a registered recipient of shared data, and of which kind (DS-231: a finance partner, insurer,
    regulator or auditor sees its own menu and dashboard).

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemberContext]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
        x_tubebe_organization=x_tubebe_organization,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> MemberContext | None:
    """Your own membership, roles and what you may do now (people only)

     For a person signed in to Tubebe ID (the Workspace): their membership of the organisation, their
    roles (DS-215) and the effective scopes (the token's scopes within the roles and the organisation's
    contract). Machine clients have no membership (403 person_required). With X-Tubebe-Organization, the
    membership of the selected organisation (DS-225). recipient says whether the organisation is itself
    a registered recipient of shared data, and of which kind (DS-231: a finance partner, insurer,
    regulator or auditor sees its own menu and dashboard).

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemberContext
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
            x_tubebe_organization=x_tubebe_organization,
        )
    ).parsed
