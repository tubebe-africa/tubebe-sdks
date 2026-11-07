# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.invitation import Invitation
from ...models.invitation_create import InvitationCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: InvitationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/invitations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Invitation | None:
    if response.status_code == 201:
        response_201 = Invitation.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Invitation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: InvitationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Invitation]:
    """Invite a colleague with roles (administrators; DS-214)

     Tubebe e-mails the single-use acceptance link to the address from no-reply@tubebe.africa once the
    invitation is created, where e-mail is configured; email_delivery says whether it was sent. The
    answer also carries the link, accept_url, once (delivery manual: your fallback, to pass on when the
    e-mail was not sent); an idempotent replay of the request does not repeat it (accept_url_withheld:
    true) and sends no second e-mail. It works until expires_at. One open invitation per address; the
    people and open invitations together stay within the plan's users allowance (409
    users_allowance_reached).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InvitationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Invitation]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: InvitationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Invitation | None:
    """Invite a colleague with roles (administrators; DS-214)

     Tubebe e-mails the single-use acceptance link to the address from no-reply@tubebe.africa once the
    invitation is created, where e-mail is configured; email_delivery says whether it was sent. The
    answer also carries the link, accept_url, once (delivery manual: your fallback, to pass on when the
    e-mail was not sent); an idempotent replay of the request does not repeat it (accept_url_withheld:
    true) and sends no second e-mail. It works until expires_at. One open invitation per address; the
    people and open invitations together stay within the plan's users allowance (409
    users_allowance_reached).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InvitationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Invitation
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: InvitationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Invitation]:
    """Invite a colleague with roles (administrators; DS-214)

     Tubebe e-mails the single-use acceptance link to the address from no-reply@tubebe.africa once the
    invitation is created, where e-mail is configured; email_delivery says whether it was sent. The
    answer also carries the link, accept_url, once (delivery manual: your fallback, to pass on when the
    e-mail was not sent); an idempotent replay of the request does not repeat it (accept_url_withheld:
    true) and sends no second e-mail. It works until expires_at. One open invitation per address; the
    people and open invitations together stay within the plan's users allowance (409
    users_allowance_reached).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InvitationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Invitation]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: InvitationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Invitation | None:
    """Invite a colleague with roles (administrators; DS-214)

     Tubebe e-mails the single-use acceptance link to the address from no-reply@tubebe.africa once the
    invitation is created, where e-mail is configured; email_delivery says whether it was sent. The
    answer also carries the link, accept_url, once (delivery manual: your fallback, to pass on when the
    e-mail was not sent); an idempotent replay of the request does not repeat it (accept_url_withheld:
    true) and sends no second e-mail. It works until expires_at. One open invitation per address; the
    people and open invitations together stay within the plan's users allowance (409
    users_allowance_reached).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (InvitationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Invitation
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
