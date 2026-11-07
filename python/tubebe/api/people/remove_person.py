# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.member import Member
from ...types import UNSET, Response, Unset


def _get_kwargs(
    member_id: str,
    *,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/people/{member_id}/remove".format(
            member_id=quote(str(member_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Member | None:
    if response.status_code == 200:
        response_200 = Member.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Member]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    member_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Member]:
    """Remove a person from your organisation (administrators)

     The person can no longer act for the organisation from their next request; Tubebe ID clears their
    organisation and ends their sessions (identity_sync). The record is kept. The organisation keeps at
    least one administrator (409 last_admin). To give access again, invite the person again.

    Args:
        member_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Member]
    """

    kwargs = _get_kwargs(
        member_id=member_id,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    member_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Member | None:
    """Remove a person from your organisation (administrators)

     The person can no longer act for the organisation from their next request; Tubebe ID clears their
    organisation and ends their sessions (identity_sync). The record is kept. The organisation keeps at
    least one administrator (409 last_admin). To give access again, invite the person again.

    Args:
        member_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Member
    """

    return sync_detailed(
        member_id=member_id,
        client=client,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    member_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Member]:
    """Remove a person from your organisation (administrators)

     The person can no longer act for the organisation from their next request; Tubebe ID clears their
    organisation and ends their sessions (identity_sync). The record is kept. The organisation keeps at
    least one administrator (409 last_admin). To give access again, invite the person again.

    Args:
        member_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Member]
    """

    kwargs = _get_kwargs(
        member_id=member_id,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    member_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Member | None:
    """Remove a person from your organisation (administrators)

     The person can no longer act for the organisation from their next request; Tubebe ID clears their
    organisation and ends their sessions (identity_sync). The record is kept. The organisation keeps at
    least one administrator (409 last_admin). To give access again, invite the person again.

    Args:
        member_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Member
    """

    return (
        await asyncio_detailed(
            member_id=member_id,
            client=client,
            idempotency_key=idempotency_key,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
