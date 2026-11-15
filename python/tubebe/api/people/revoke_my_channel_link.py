# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.channel_link import ChannelLink
from ...types import UNSET, Response, Unset


def _get_kwargs(
    link_id: str,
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
        "method": "post",
        "url": "/people/me/channel-links/{link_id}/revoke".format(
            link_id=quote(str(link_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ChannelLink | None:
    if response.status_code == 200:
        response_200 = ChannelLink.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ChannelLink]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    link_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> Response[ChannelLink]:
    """Unlink one of your messaging accounts (people only; never an AI agent)

     Revokes the link: messages from that account are no longer acted on for you (they get the linking
    prompt again). Only your own links can be revoked here; an administrator revokes anyone's when a
    membership ends. An already revoked link is 409 already_revoked; a link that is not yours is 404.

    Args:
        link_id (str):
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelLink]
    """

    kwargs = _get_kwargs(
        link_id=link_id,
        tubebe_version=tubebe_version,
        x_tubebe_organization=x_tubebe_organization,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    link_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> ChannelLink | None:
    """Unlink one of your messaging accounts (people only; never an AI agent)

     Revokes the link: messages from that account are no longer acted on for you (they get the linking
    prompt again). Only your own links can be revoked here; an administrator revokes anyone's when a
    membership ends. An already revoked link is 409 already_revoked; a link that is not yours is 404.

    Args:
        link_id (str):
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelLink
    """

    return sync_detailed(
        link_id=link_id,
        client=client,
        tubebe_version=tubebe_version,
        x_tubebe_organization=x_tubebe_organization,
    ).parsed


async def asyncio_detailed(
    link_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> Response[ChannelLink]:
    """Unlink one of your messaging accounts (people only; never an AI agent)

     Revokes the link: messages from that account are no longer acted on for you (they get the linking
    prompt again). Only your own links can be revoked here; an administrator revokes anyone's when a
    membership ends. An already revoked link is 409 already_revoked; a link that is not yours is 404.

    Args:
        link_id (str):
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelLink]
    """

    kwargs = _get_kwargs(
        link_id=link_id,
        tubebe_version=tubebe_version,
        x_tubebe_organization=x_tubebe_organization,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    link_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> ChannelLink | None:
    """Unlink one of your messaging accounts (people only; never an AI agent)

     Revokes the link: messages from that account are no longer acted on for you (they get the linking
    prompt again). Only your own links can be revoked here; an administrator revokes anyone's when a
    membership ends. An already revoked link is 409 already_revoked; a link that is not yours is 404.

    Args:
        link_id (str):
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelLink
    """

    return (
        await asyncio_detailed(
            link_id=link_id,
            client=client,
            tubebe_version=tubebe_version,
            x_tubebe_organization=x_tubebe_organization,
        )
    ).parsed
