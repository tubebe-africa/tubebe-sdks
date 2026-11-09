# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.integration_message import IntegrationMessage
from ...models.integration_message_create import IntegrationMessageCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: IntegrationMessageCreate,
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
        "url": "/integration-messages",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> IntegrationMessage | None:
    if response.status_code == 200:
        response_200 = IntegrationMessage.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = IntegrationMessage.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[IntegrationMessage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: IntegrationMessageCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[IntegrationMessage]:
    """Record a message a connector handled (its SHA-256, never its content)

     Idempotent by connection and external_id: the first call creates the message (201), later ones bring
    it up to date (200). The same external_id in the other direction is 409 direction_mismatch. A
    contained connection records nothing (403 connection_contained); a disabled one answers 409
    invalid_state. While connector_kit_enabled is off for your organisation (sandbox on, production off)
    this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (IntegrationMessageCreate): The same external_id on the same connection updates the
            message (200), so a connector may record each step.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IntegrationMessage]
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
    body: IntegrationMessageCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> IntegrationMessage | None:
    """Record a message a connector handled (its SHA-256, never its content)

     Idempotent by connection and external_id: the first call creates the message (201), later ones bring
    it up to date (200). The same external_id in the other direction is 409 direction_mismatch. A
    contained connection records nothing (403 connection_contained); a disabled one answers 409
    invalid_state. While connector_kit_enabled is off for your organisation (sandbox on, production off)
    this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (IntegrationMessageCreate): The same external_id on the same connection updates the
            message (200), so a connector may record each step.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IntegrationMessage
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
    body: IntegrationMessageCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[IntegrationMessage]:
    """Record a message a connector handled (its SHA-256, never its content)

     Idempotent by connection and external_id: the first call creates the message (201), later ones bring
    it up to date (200). The same external_id in the other direction is 409 direction_mismatch. A
    contained connection records nothing (403 connection_contained); a disabled one answers 409
    invalid_state. While connector_kit_enabled is off for your organisation (sandbox on, production off)
    this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (IntegrationMessageCreate): The same external_id on the same connection updates the
            message (200), so a connector may record each step.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IntegrationMessage]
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
    body: IntegrationMessageCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> IntegrationMessage | None:
    """Record a message a connector handled (its SHA-256, never its content)

     Idempotent by connection and external_id: the first call creates the message (201), later ones bring
    it up to date (200). The same external_id in the other direction is 409 direction_mismatch. A
    contained connection records nothing (403 connection_contained); a disabled one answers 409
    invalid_state. While connector_kit_enabled is off for your organisation (sandbox on, production off)
    this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (IntegrationMessageCreate): The same external_id on the same connection updates the
            message (200), so a connector may record each step.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IntegrationMessage
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
