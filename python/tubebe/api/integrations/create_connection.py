# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.connection import Connection
from ...models.connection_create import ConnectionCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ConnectionCreate,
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
        "url": "/connections",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Connection | None:
    if response.status_code == 201:
        response_201 = Connection.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Connection]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ConnectionCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Connection]:
    """Register a connection to one of your external systems (no credentials)

     Records an ERP, WMS, POS, e-commerce store or carrier TMS your organisation connects, so its writes
    can carry their origin and its sync failures can be reported as integration exceptions. Tubebe
    stores no credential of the external system. A second connection with the same display name, while
    the first is not disabled, is 409 duplicate_connection. While connect_connection_allowance_enforced
    is on for your organisation (off in both environments today), a connection above your plan's
    connector allowance (GET /entitlements; a disabled connection frees its place, a paused one keeps
    it) is 409 connection_allowance_reached. A connector names its connection in the `Tubebe-Connection`
    header on every call it makes, reads included, so Tubebe can meter a connector's own sync apart from
    your application's calls. A partner app creating the connection for a business may name its own
    listing in `partner_listing_id` (published or certified; anything else is 422 unknown_listing, the
    same for every listing that cannot be named); the connection stays the business's own and the
    partner gets no access to it. While connector_kit_enabled is off for your organisation (sandbox on,
    production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionCreate): No credential of the external system is accepted here (a field
            such as credentials is refused as unknown_field).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Connection]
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
    body: ConnectionCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Connection | None:
    """Register a connection to one of your external systems (no credentials)

     Records an ERP, WMS, POS, e-commerce store or carrier TMS your organisation connects, so its writes
    can carry their origin and its sync failures can be reported as integration exceptions. Tubebe
    stores no credential of the external system. A second connection with the same display name, while
    the first is not disabled, is 409 duplicate_connection. While connect_connection_allowance_enforced
    is on for your organisation (off in both environments today), a connection above your plan's
    connector allowance (GET /entitlements; a disabled connection frees its place, a paused one keeps
    it) is 409 connection_allowance_reached. A connector names its connection in the `Tubebe-Connection`
    header on every call it makes, reads included, so Tubebe can meter a connector's own sync apart from
    your application's calls. A partner app creating the connection for a business may name its own
    listing in `partner_listing_id` (published or certified; anything else is 422 unknown_listing, the
    same for every listing that cannot be named); the connection stays the business's own and the
    partner gets no access to it. While connector_kit_enabled is off for your organisation (sandbox on,
    production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionCreate): No credential of the external system is accepted here (a field
            such as credentials is refused as unknown_field).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Connection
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
    body: ConnectionCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Connection]:
    """Register a connection to one of your external systems (no credentials)

     Records an ERP, WMS, POS, e-commerce store or carrier TMS your organisation connects, so its writes
    can carry their origin and its sync failures can be reported as integration exceptions. Tubebe
    stores no credential of the external system. A second connection with the same display name, while
    the first is not disabled, is 409 duplicate_connection. While connect_connection_allowance_enforced
    is on for your organisation (off in both environments today), a connection above your plan's
    connector allowance (GET /entitlements; a disabled connection frees its place, a paused one keeps
    it) is 409 connection_allowance_reached. A connector names its connection in the `Tubebe-Connection`
    header on every call it makes, reads included, so Tubebe can meter a connector's own sync apart from
    your application's calls. A partner app creating the connection for a business may name its own
    listing in `partner_listing_id` (published or certified; anything else is 422 unknown_listing, the
    same for every listing that cannot be named); the connection stays the business's own and the
    partner gets no access to it. While connector_kit_enabled is off for your organisation (sandbox on,
    production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionCreate): No credential of the external system is accepted here (a field
            such as credentials is refused as unknown_field).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Connection]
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
    body: ConnectionCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Connection | None:
    """Register a connection to one of your external systems (no credentials)

     Records an ERP, WMS, POS, e-commerce store or carrier TMS your organisation connects, so its writes
    can carry their origin and its sync failures can be reported as integration exceptions. Tubebe
    stores no credential of the external system. A second connection with the same display name, while
    the first is not disabled, is 409 duplicate_connection. While connect_connection_allowance_enforced
    is on for your organisation (off in both environments today), a connection above your plan's
    connector allowance (GET /entitlements; a disabled connection frees its place, a paused one keeps
    it) is 409 connection_allowance_reached. A connector names its connection in the `Tubebe-Connection`
    header on every call it makes, reads included, so Tubebe can meter a connector's own sync apart from
    your application's calls. A partner app creating the connection for a business may name its own
    listing in `partner_listing_id` (published or certified; anything else is 422 unknown_listing, the
    same for every listing that cannot be named); the connection stays the business's own and the
    partner gets no access to it. While connector_kit_enabled is off for your organisation (sandbox on,
    production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionCreate): No credential of the external system is accepted here (a field
            such as credentials is refused as unknown_field).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Connection
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
