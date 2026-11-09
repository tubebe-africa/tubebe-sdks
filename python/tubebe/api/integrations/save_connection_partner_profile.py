# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.connection_partner_profile import ConnectionPartnerProfile
from ...models.connection_partner_profile_save import ConnectionPartnerProfileSave
from ...types import UNSET, Response, Unset


def _get_kwargs(
    connection_id: str,
    *,
    body: ConnectionPartnerProfileSave,
    if_match: str,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/connections/{connection_id}/partner-profile/versions".format(
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConnectionPartnerProfile | None:
    if response.status_code == 201:
        response_201 = ConnectionPartnerProfile.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConnectionPartnerProfile]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    body: ConnectionPartnerProfileSave,
    if_match: str,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionPartnerProfile]:
    """Save a new version of a connection's partner profile

     The whole profile, with a note saying why. If-Match is required: the current version's ETag ("v0"
    for the first save), so two people editing the profile never overwrite each other (412 when it
    changed meanwhile). A code-list override for a template of Tubebe's own library must name a list the
    template lets a profile override (422 otherwise). A contained connection changes nothing (403
    connection_contained); a disabled one answers 409 invalid_state. While connector_kit_enabled is off
    for your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        connection_id (str):
        if_match (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionPartnerProfileSave):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionPartnerProfile]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    body: ConnectionPartnerProfileSave,
    if_match: str,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionPartnerProfile | None:
    """Save a new version of a connection's partner profile

     The whole profile, with a note saying why. If-Match is required: the current version's ETag ("v0"
    for the first save), so two people editing the profile never overwrite each other (412 when it
    changed meanwhile). A code-list override for a template of Tubebe's own library must name a list the
    template lets a profile override (422 otherwise). A contained connection changes nothing (403
    connection_contained); a disabled one answers 409 invalid_state. While connector_kit_enabled is off
    for your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        connection_id (str):
        if_match (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionPartnerProfileSave):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionPartnerProfile
    """

    return sync_detailed(
        connection_id=connection_id,
        client=client,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    body: ConnectionPartnerProfileSave,
    if_match: str,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionPartnerProfile]:
    """Save a new version of a connection's partner profile

     The whole profile, with a note saying why. If-Match is required: the current version's ETag ("v0"
    for the first save), so two people editing the profile never overwrite each other (412 when it
    changed meanwhile). A code-list override for a template of Tubebe's own library must name a list the
    template lets a profile override (422 otherwise). A contained connection changes nothing (403
    connection_contained); a disabled one answers 409 invalid_state. While connector_kit_enabled is off
    for your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        connection_id (str):
        if_match (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionPartnerProfileSave):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionPartnerProfile]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    body: ConnectionPartnerProfileSave,
    if_match: str,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionPartnerProfile | None:
    """Save a new version of a connection's partner profile

     The whole profile, with a note saying why. If-Match is required: the current version's ETag ("v0"
    for the first save), so two people editing the profile never overwrite each other (412 when it
    changed meanwhile). A code-list override for a template of Tubebe's own library must name a list the
    template lets a profile override (422 otherwise). A contained connection changes nothing (403
    connection_contained); a disabled one answers 409 invalid_state. While connector_kit_enabled is off
    for your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        connection_id (str):
        if_match (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionPartnerProfileSave):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionPartnerProfile
    """

    return (
        await asyncio_detailed(
            connection_id=connection_id,
            client=client,
            body=body,
            if_match=if_match,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
