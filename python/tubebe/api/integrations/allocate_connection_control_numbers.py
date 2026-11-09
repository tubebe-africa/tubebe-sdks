# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.control_number_allocate import ControlNumberAllocate
from ...models.control_numbers import ControlNumbers
from ...types import UNSET, Response, Unset


def _get_kwargs(
    connection_id: str,
    *,
    body: ControlNumberAllocate,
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
        "url": "/connections/{connection_id}/control-numbers".format(
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ControlNumbers | None:
    if response.status_code == 200:
        response_200 = ControlNumbers.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ControlNumbers]:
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
    body: ControlNumberAllocate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ControlNumbers]:
    """Allocate the next control numbers of one of the partner profile's sequences

     Interchange, group and transaction numbers for the partner's syntax, allocated by Tubebe so that two
    instances of a connector never send the same one, and kept across restarts. The kind must be a
    sequence of the current profile. Send an Idempotency-Key: a retried call then gets the same numbers
    rather than new ones. A contained connection changes nothing (403 connection_contained); a disabled
    one answers 409 invalid_state. While connector_kit_enabled is off for your organisation (sandbox on,
    production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ControlNumberAllocate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControlNumbers]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        body=body,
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
    body: ControlNumberAllocate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ControlNumbers | None:
    """Allocate the next control numbers of one of the partner profile's sequences

     Interchange, group and transaction numbers for the partner's syntax, allocated by Tubebe so that two
    instances of a connector never send the same one, and kept across restarts. The kind must be a
    sequence of the current profile. Send an Idempotency-Key: a retried call then gets the same numbers
    rather than new ones. A contained connection changes nothing (403 connection_contained); a disabled
    one answers 409 invalid_state. While connector_kit_enabled is off for your organisation (sandbox on,
    production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ControlNumberAllocate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControlNumbers
    """

    return sync_detailed(
        connection_id=connection_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    body: ControlNumberAllocate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ControlNumbers]:
    """Allocate the next control numbers of one of the partner profile's sequences

     Interchange, group and transaction numbers for the partner's syntax, allocated by Tubebe so that two
    instances of a connector never send the same one, and kept across restarts. The kind must be a
    sequence of the current profile. Send an Idempotency-Key: a retried call then gets the same numbers
    rather than new ones. A contained connection changes nothing (403 connection_contained); a disabled
    one answers 409 invalid_state. While connector_kit_enabled is off for your organisation (sandbox on,
    production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ControlNumberAllocate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControlNumbers]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    body: ControlNumberAllocate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ControlNumbers | None:
    """Allocate the next control numbers of one of the partner profile's sequences

     Interchange, group and transaction numbers for the partner's syntax, allocated by Tubebe so that two
    instances of a connector never send the same one, and kept across restarts. The kind must be a
    sequence of the current profile. Send an Idempotency-Key: a retried call then gets the same numbers
    rather than new ones. A contained connection changes nothing (403 connection_contained); a disabled
    one answers 409 invalid_state. While connector_kit_enabled is off for your organisation (sandbox on,
    production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ControlNumberAllocate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControlNumbers
    """

    return (
        await asyncio_detailed(
            connection_id=connection_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
