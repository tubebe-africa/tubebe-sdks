# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.member_terms_accept import MemberTermsAccept
from ...models.member_terms_acceptance import MemberTermsAcceptance
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: MemberTermsAccept,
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
        "url": "/people/me/terms",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> MemberTermsAcceptance | None:
    if response.status_code == 201:
        response_201 = MemberTermsAcceptance.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[MemberTermsAcceptance]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: MemberTermsAccept,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> Response[MemberTermsAcceptance]:
    """Accept the terms you have still to accept (people only; never an AI agent)

     Records your acceptance of every pending document at once (an append-only record: the document, its
    version, the SHA-256 of the text shown and its language, how and where, and the time). A missing
    document is 422 acceptances must_include_<document>, an earlier version not_current; with nothing
    pending, 409 nothing_to_accept. Only the person accepts: machine clients are refused (403
    person_required).

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):
        body (MemberTermsAccept):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemberTermsAcceptance]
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
    body: MemberTermsAccept,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> MemberTermsAcceptance | None:
    """Accept the terms you have still to accept (people only; never an AI agent)

     Records your acceptance of every pending document at once (an append-only record: the document, its
    version, the SHA-256 of the text shown and its language, how and where, and the time). A missing
    document is 422 acceptances must_include_<document>, an earlier version not_current; with nothing
    pending, 409 nothing_to_accept. Only the person accepts: machine clients are refused (403
    person_required).

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):
        body (MemberTermsAccept):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemberTermsAcceptance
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
    body: MemberTermsAccept,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> Response[MemberTermsAcceptance]:
    """Accept the terms you have still to accept (people only; never an AI agent)

     Records your acceptance of every pending document at once (an append-only record: the document, its
    version, the SHA-256 of the text shown and its language, how and where, and the time). A missing
    document is 422 acceptances must_include_<document>, an earlier version not_current; with nothing
    pending, 409 nothing_to_accept. Only the person accepts: machine clients are refused (403
    person_required).

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):
        body (MemberTermsAccept):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemberTermsAcceptance]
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
    body: MemberTermsAccept,
    tubebe_version: str | Unset = UNSET,
    x_tubebe_organization: str | Unset = UNSET,
) -> MemberTermsAcceptance | None:
    """Accept the terms you have still to accept (people only; never an AI agent)

     Records your acceptance of every pending document at once (an append-only record: the document, its
    version, the SHA-256 of the text shown and its language, how and where, and the time). A missing
    document is 422 acceptances must_include_<document>, an earlier version not_current; with nothing
    pending, 409 nothing_to_accept. Only the person accepts: machine clients are refused (403
    person_required).

    Args:
        tubebe_version (str | Unset):
        x_tubebe_organization (str | Unset):
        body (MemberTermsAccept):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemberTermsAcceptance
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_version=tubebe_version,
            x_tubebe_organization=x_tubebe_organization,
        )
    ).parsed
