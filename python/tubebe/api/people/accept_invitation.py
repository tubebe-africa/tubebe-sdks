# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.invitation_accept import InvitationAccept
from ...models.invitation_acceptance import InvitationAcceptance
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: InvitationAccept,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/invitations/accept",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> InvitationAcceptance | None:
    if response.status_code == 200:
        response_200 = InvitationAcceptance.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[InvitationAcceptance]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: InvitationAccept,
    tubebe_version: str | Unset = UNSET,
) -> Response[InvitationAcceptance]:
    """Accept an invitation with its token (no bearer token; the invited person has no account yet)

     Called by the Workspace's acceptance page with the token from the invitation link. The only
    operation without a bearer token: the token is the credential, single-use and expiring. For a new
    address Tubebe ID creates the account and e-mails the person its own set-up link, where they verify
    the address, choose their password and enrol their authenticator (next_step check_email); an
    existing account without an organisation is linked (next_step sign_in). Refused for an account of
    another organisation (409 member_of_another_organization), and for a used (invitation_used), revoked
    (invitation_revoked) or expired (invitation_expired) invitation; an unknown token is 404. Limited
    per address. While GET /terms/required lists documents, acceptances names each one (the person's
    clickwrap; 422 otherwise, before anything is used up) and the acceptance is recorded with the
    membership.

    Args:
        tubebe_version (str | Unset):
        body (InvitationAccept):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvitationAcceptance]
    """

    kwargs = _get_kwargs(
        body=body,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: InvitationAccept,
    tubebe_version: str | Unset = UNSET,
) -> InvitationAcceptance | None:
    """Accept an invitation with its token (no bearer token; the invited person has no account yet)

     Called by the Workspace's acceptance page with the token from the invitation link. The only
    operation without a bearer token: the token is the credential, single-use and expiring. For a new
    address Tubebe ID creates the account and e-mails the person its own set-up link, where they verify
    the address, choose their password and enrol their authenticator (next_step check_email); an
    existing account without an organisation is linked (next_step sign_in). Refused for an account of
    another organisation (409 member_of_another_organization), and for a used (invitation_used), revoked
    (invitation_revoked) or expired (invitation_expired) invitation; an unknown token is 404. Limited
    per address. While GET /terms/required lists documents, acceptances names each one (the person's
    clickwrap; 422 otherwise, before anything is used up) and the acceptance is recorded with the
    membership.

    Args:
        tubebe_version (str | Unset):
        body (InvitationAccept):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvitationAcceptance
    """

    return sync_detailed(
        client=client,
        body=body,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: InvitationAccept,
    tubebe_version: str | Unset = UNSET,
) -> Response[InvitationAcceptance]:
    """Accept an invitation with its token (no bearer token; the invited person has no account yet)

     Called by the Workspace's acceptance page with the token from the invitation link. The only
    operation without a bearer token: the token is the credential, single-use and expiring. For a new
    address Tubebe ID creates the account and e-mails the person its own set-up link, where they verify
    the address, choose their password and enrol their authenticator (next_step check_email); an
    existing account without an organisation is linked (next_step sign_in). Refused for an account of
    another organisation (409 member_of_another_organization), and for a used (invitation_used), revoked
    (invitation_revoked) or expired (invitation_expired) invitation; an unknown token is 404. Limited
    per address. While GET /terms/required lists documents, acceptances names each one (the person's
    clickwrap; 422 otherwise, before anything is used up) and the acceptance is recorded with the
    membership.

    Args:
        tubebe_version (str | Unset):
        body (InvitationAccept):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvitationAcceptance]
    """

    kwargs = _get_kwargs(
        body=body,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: InvitationAccept,
    tubebe_version: str | Unset = UNSET,
) -> InvitationAcceptance | None:
    """Accept an invitation with its token (no bearer token; the invited person has no account yet)

     Called by the Workspace's acceptance page with the token from the invitation link. The only
    operation without a bearer token: the token is the credential, single-use and expiring. For a new
    address Tubebe ID creates the account and e-mails the person its own set-up link, where they verify
    the address, choose their password and enrol their authenticator (next_step check_email); an
    existing account without an organisation is linked (next_step sign_in). Refused for an account of
    another organisation (409 member_of_another_organization), and for a used (invitation_used), revoked
    (invitation_revoked) or expired (invitation_expired) invitation; an unknown token is 404. Limited
    per address. While GET /terms/required lists documents, acceptances names each one (the person's
    clickwrap; 422 otherwise, before anything is used up) and the acceptance is recorded with the
    membership.

    Args:
        tubebe_version (str | Unset):
        body (InvitationAccept):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvitationAcceptance
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_version=tubebe_version,
        )
    ).parsed
