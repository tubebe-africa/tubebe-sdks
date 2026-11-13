# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.connection import Connection
from ...types import UNSET, Response, Unset


def _get_kwargs(
    connection_id: str,
    *,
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
        "url": "/connections/{connection_id}/resume".format(
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Connection | None:
    if response.status_code == 200:
        response_200 = Connection.from_dict(response.json())

        return response_200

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
    connection_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Connection]:
    """Resume a paused connection (an Admin, signed in as a person)

     Dormancy: a paused connection is active again and a new idle stretch starts; its connector resumes
    from where it stopped. Only an Admin of your organisation signed in to Tubebe ID may resume (403
    person_required for an API key, a machine client or an AI agent; 403 role_not_permitted for another
    role). 409 invalid_state when the connection is not paused or is disabled. A connection Tubebe
    paused for inactivity gave up its place in the connector allowance (with
    connect_active_connection_billing on, every paused connection did): while
    connect_connection_allowance_enforced is on, resuming it when every place is taken answers 409
    connection_allowance_reached and it stays paused. While connect_idle_pause_enabled is off for your
    organisation (off in the sandbox and in production) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        connection_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Connection]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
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
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Connection | None:
    """Resume a paused connection (an Admin, signed in as a person)

     Dormancy: a paused connection is active again and a new idle stretch starts; its connector resumes
    from where it stopped. Only an Admin of your organisation signed in to Tubebe ID may resume (403
    person_required for an API key, a machine client or an AI agent; 403 role_not_permitted for another
    role). 409 invalid_state when the connection is not paused or is disabled. A connection Tubebe
    paused for inactivity gave up its place in the connector allowance (with
    connect_active_connection_billing on, every paused connection did): while
    connect_connection_allowance_enforced is on, resuming it when every place is taken answers 409
    connection_allowance_reached and it stays paused. While connect_idle_pause_enabled is off for your
    organisation (off in the sandbox and in production) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        connection_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Connection
    """

    return sync_detailed(
        connection_id=connection_id,
        client=client,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Connection]:
    """Resume a paused connection (an Admin, signed in as a person)

     Dormancy: a paused connection is active again and a new idle stretch starts; its connector resumes
    from where it stopped. Only an Admin of your organisation signed in to Tubebe ID may resume (403
    person_required for an API key, a machine client or an AI agent; 403 role_not_permitted for another
    role). 409 invalid_state when the connection is not paused or is disabled. A connection Tubebe
    paused for inactivity gave up its place in the connector allowance (with
    connect_active_connection_billing on, every paused connection did): while
    connect_connection_allowance_enforced is on, resuming it when every place is taken answers 409
    connection_allowance_reached and it stays paused. While connect_idle_pause_enabled is off for your
    organisation (off in the sandbox and in production) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        connection_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Connection]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    connection_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Connection | None:
    """Resume a paused connection (an Admin, signed in as a person)

     Dormancy: a paused connection is active again and a new idle stretch starts; its connector resumes
    from where it stopped. Only an Admin of your organisation signed in to Tubebe ID may resume (403
    person_required for an API key, a machine client or an AI agent; 403 role_not_permitted for another
    role). 409 invalid_state when the connection is not paused or is disabled. A connection Tubebe
    paused for inactivity gave up its place in the connector allowance (with
    connect_active_connection_billing on, every paused connection did): while
    connect_connection_allowance_enforced is on, resuming it when every place is taken answers 409
    connection_allowance_reached and it stays paused. While connect_idle_pause_enabled is off for your
    organisation (off in the sandbox and in production) this operation answers 404 exactly as an unknown
    path (text, not a problem).

    Args:
        connection_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Connection
    """

    return (
        await asyncio_detailed(
            connection_id=connection_id,
            client=client,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
