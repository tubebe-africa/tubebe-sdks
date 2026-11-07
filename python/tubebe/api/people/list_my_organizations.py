# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.organization_membership_list import OrganizationMembershipList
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
        "url": "/people/me/organizations",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> OrganizationMembershipList | None:
    if response.status_code == 200:
        response_200 = OrganizationMembershipList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[OrganizationMembershipList]:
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
) -> Response[OrganizationMembershipList]:
    """The organisations you belong to, with your roles in each (people only; company switching)

     For a person signed in to Tubebe ID: every organisation they are an active member of, oldest
    membership first, with their roles there (DS-225, company switching; the Workspace's switcher lists
    these). home marks the organisation the token names (tubebe_org); current marks the one this call
    acts for. Send another one's ID in X-Tubebe-Organization to act for it. This operation answers even
    when the person is no longer a member of the token's organisation, so they can still find the
    others. Machine clients: 403 person_required.

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationMembershipList]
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
) -> OrganizationMembershipList | None:
    """The organisations you belong to, with your roles in each (people only; company switching)

     For a person signed in to Tubebe ID: every organisation they are an active member of, oldest
    membership first, with their roles there (DS-225, company switching; the Workspace's switcher lists
    these). home marks the organisation the token names (tubebe_org); current marks the one this call
    acts for. Send another one's ID in X-Tubebe-Organization to act for it. This operation answers even
    when the person is no longer a member of the token's organisation, so they can still find the
    others. Machine clients: 403 person_required.

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationMembershipList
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
) -> Response[OrganizationMembershipList]:
    """The organisations you belong to, with your roles in each (people only; company switching)

     For a person signed in to Tubebe ID: every organisation they are an active member of, oldest
    membership first, with their roles there (DS-225, company switching; the Workspace's switcher lists
    these). home marks the organisation the token names (tubebe_org); current marks the one this call
    acts for. Send another one's ID in X-Tubebe-Organization to act for it. This operation answers even
    when the person is no longer a member of the token's organisation, so they can still find the
    others. Machine clients: 403 person_required.

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationMembershipList]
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
) -> OrganizationMembershipList | None:
    """The organisations you belong to, with your roles in each (people only; company switching)

     For a person signed in to Tubebe ID: every organisation they are an active member of, oldest
    membership first, with their roles there (DS-225, company switching; the Workspace's switcher lists
    these). home marks the organisation the token names (tubebe_org); current marks the one this call
    acts for. Send another one's ID in X-Tubebe-Organization to act for it. This operation answers even
    when the person is no longer a member of the token's organisation, so they can still find the
    others. Machine clients: 403 person_required.

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationMembershipList
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
            x_tubebe_organization=x_tubebe_organization,
        )
    ).parsed
