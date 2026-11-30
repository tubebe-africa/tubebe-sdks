# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.channel_link_code import ChannelLinkCode
from ...models.channel_link_code_create import ChannelLinkCodeCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ChannelLinkCodeCreate,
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
        "url": "/people/me/channel-links",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ChannelLinkCode | None:
    if response.status_code == 201:
        response_201 = ChannelLinkCode.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ChannelLinkCode]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ChannelLinkCodeCreate,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> Response[ChannelLinkCode]:
    """Get a one-time code to link a messaging account (people only; never an AI agent)

     Returns a six-digit code to send, as a message, from the messaging account you want to link to the
    number (WhatsApp) or the bot (Telegram) in send_to. The code works once, for valid_for_minutes, and
    is shown only in this answer (Tubebe keeps a hash). deep_link opens the chat with the code already
    in it, for a QR code or a button on the phone. When the message arrives the account is linked to you
    in this organisation and you get a confirmation in the chat. A number that is already linked (to you
    or to someone else) is not moved: it is unlinked first, in Settings → Messaging, by the person it is
    linked to or by an administrator. Only the person asks (403 person_required); 403 flag_off while
    linking is not enabled for the organisation; 503 channel_not_configured where the channel is not set
    up.

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):
        body (ChannelLinkCodeCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelLinkCode]
    """

    kwargs = _get_kwargs(
        body=body,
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
    body: ChannelLinkCodeCreate,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> ChannelLinkCode | None:
    """Get a one-time code to link a messaging account (people only; never an AI agent)

     Returns a six-digit code to send, as a message, from the messaging account you want to link to the
    number (WhatsApp) or the bot (Telegram) in send_to. The code works once, for valid_for_minutes, and
    is shown only in this answer (Tubebe keeps a hash). deep_link opens the chat with the code already
    in it, for a QR code or a button on the phone. When the message arrives the account is linked to you
    in this organisation and you get a confirmation in the chat. A number that is already linked (to you
    or to someone else) is not moved: it is unlinked first, in Settings → Messaging, by the person it is
    linked to or by an administrator. Only the person asks (403 person_required); 403 flag_off while
    linking is not enabled for the organisation; 503 channel_not_configured where the channel is not set
    up.

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):
        body (ChannelLinkCodeCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelLinkCode
    """

    return sync_detailed(
        client=client,
        body=body,
        tubebe_version=tubebe_version,
        x_tubebe_organization=x_tubebe_organization,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ChannelLinkCodeCreate,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> Response[ChannelLinkCode]:
    """Get a one-time code to link a messaging account (people only; never an AI agent)

     Returns a six-digit code to send, as a message, from the messaging account you want to link to the
    number (WhatsApp) or the bot (Telegram) in send_to. The code works once, for valid_for_minutes, and
    is shown only in this answer (Tubebe keeps a hash). deep_link opens the chat with the code already
    in it, for a QR code or a button on the phone. When the message arrives the account is linked to you
    in this organisation and you get a confirmation in the chat. A number that is already linked (to you
    or to someone else) is not moved: it is unlinked first, in Settings → Messaging, by the person it is
    linked to or by an administrator. Only the person asks (403 person_required); 403 flag_off while
    linking is not enabled for the organisation; 503 channel_not_configured where the channel is not set
    up.

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):
        body (ChannelLinkCodeCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelLinkCode]
    """

    kwargs = _get_kwargs(
        body=body,
        tubebe_version=tubebe_version,
        x_tubebe_organization=x_tubebe_organization,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ChannelLinkCodeCreate,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> ChannelLinkCode | None:
    """Get a one-time code to link a messaging account (people only; never an AI agent)

     Returns a six-digit code to send, as a message, from the messaging account you want to link to the
    number (WhatsApp) or the bot (Telegram) in send_to. The code works once, for valid_for_minutes, and
    is shown only in this answer (Tubebe keeps a hash). deep_link opens the chat with the code already
    in it, for a QR code or a button on the phone. When the message arrives the account is linked to you
    in this organisation and you get a confirmation in the chat. A number that is already linked (to you
    or to someone else) is not moved: it is unlinked first, in Settings → Messaging, by the person it is
    linked to or by an administrator. Only the person asks (403 person_required); 403 flag_off while
    linking is not enabled for the organisation; 503 channel_not_configured where the channel is not set
    up.

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):
        body (ChannelLinkCodeCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelLinkCode
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_version=tubebe_version,
            x_tubebe_organization=x_tubebe_organization,
        )
    ).parsed
