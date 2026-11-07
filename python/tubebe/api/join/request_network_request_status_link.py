# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.network_request_status_link_accepted import (
    NetworkRequestStatusLinkAccepted,
)
from ...models.network_request_status_link_create import NetworkRequestStatusLinkCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: NetworkRequestStatusLinkCreate,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/network-requests/status-links",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> NetworkRequestStatusLinkAccepted | None:
    if response.status_code == 202:
        response_202 = NetworkRequestStatusLinkAccepted.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[NetworkRequestStatusLinkAccepted]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkRequestStatusLinkCreate,
    tubebe_version: str | Unset = UNSET,
) -> Response[NetworkRequestStatusLinkAccepted]:
    """Ask for a link to see where your request stands (by reference)

     Public and unauthenticated (DS-320, G-04). Send the reference from your confirmation e-mail and the
    contact e-mail you gave. When both match a request, Tubebe e-mails a one-time link to the request's
    status to the e-mail on record (never to an address sent here): it works for 24 hours, and for 30
    minutes once opened. The answer is the same 202 whether or not they matched, and is sent before any
    e-mail. At most 5 links a day per request. Limited to 10 per hour per network and 5 per hour per
    reference (429 with Retry-After). Audited (the network range, never the address or the e-mail).
    While network_join_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (NetworkRequestStatusLinkCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkRequestStatusLinkAccepted]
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
    body: NetworkRequestStatusLinkCreate,
    tubebe_version: str | Unset = UNSET,
) -> NetworkRequestStatusLinkAccepted | None:
    """Ask for a link to see where your request stands (by reference)

     Public and unauthenticated (DS-320, G-04). Send the reference from your confirmation e-mail and the
    contact e-mail you gave. When both match a request, Tubebe e-mails a one-time link to the request's
    status to the e-mail on record (never to an address sent here): it works for 24 hours, and for 30
    minutes once opened. The answer is the same 202 whether or not they matched, and is sent before any
    e-mail. At most 5 links a day per request. Limited to 10 per hour per network and 5 per hour per
    reference (429 with Retry-After). Audited (the network range, never the address or the e-mail).
    While network_join_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (NetworkRequestStatusLinkCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkRequestStatusLinkAccepted
    """

    return sync_detailed(
        client=client,
        body=body,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkRequestStatusLinkCreate,
    tubebe_version: str | Unset = UNSET,
) -> Response[NetworkRequestStatusLinkAccepted]:
    """Ask for a link to see where your request stands (by reference)

     Public and unauthenticated (DS-320, G-04). Send the reference from your confirmation e-mail and the
    contact e-mail you gave. When both match a request, Tubebe e-mails a one-time link to the request's
    status to the e-mail on record (never to an address sent here): it works for 24 hours, and for 30
    minutes once opened. The answer is the same 202 whether or not they matched, and is sent before any
    e-mail. At most 5 links a day per request. Limited to 10 per hour per network and 5 per hour per
    reference (429 with Retry-After). Audited (the network range, never the address or the e-mail).
    While network_join_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (NetworkRequestStatusLinkCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkRequestStatusLinkAccepted]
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
    body: NetworkRequestStatusLinkCreate,
    tubebe_version: str | Unset = UNSET,
) -> NetworkRequestStatusLinkAccepted | None:
    """Ask for a link to see where your request stands (by reference)

     Public and unauthenticated (DS-320, G-04). Send the reference from your confirmation e-mail and the
    contact e-mail you gave. When both match a request, Tubebe e-mails a one-time link to the request's
    status to the e-mail on record (never to an address sent here): it works for 24 hours, and for 30
    minutes once opened. The answer is the same 202 whether or not they matched, and is sent before any
    e-mail. At most 5 links a day per request. Limited to 10 per hour per network and 5 per hour per
    reference (429 with Retry-After). Audited (the network range, never the address or the e-mail).
    While network_join_enabled is off this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (NetworkRequestStatusLinkCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkRequestStatusLinkAccepted
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_version=tubebe_version,
        )
    ).parsed
