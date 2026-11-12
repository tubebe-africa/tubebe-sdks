# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.connection_spending_cap import ConnectionSpendingCap
from ...models.connection_spending_cap_input import ConnectionSpendingCapInput
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ConnectionSpendingCapInput,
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
        "url": "/connection-spending-cap",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConnectionSpendingCap | None:
    if response.status_code == 200:
        response_200 = ConnectionSpendingCap.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConnectionSpendingCap]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ConnectionSpendingCapInput,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionSpendingCap]:
    """Set, change or remove your monthly Connect spending cap (an Admin, signed in)

     A new version of the cap: the amount in KES (null removes it) and the mode, alert (the default: a
    warning at 80% and at 100%, nothing blocked) or pause (at 100%, new orders, products, stock
    movements and reservations sent through a connection are held with 409 spending_cap_reached; the
    connector sends them again and they go through once each when the cap is raised or removed, the mode
    is set back to alert, or the month ends). Only a person signed in to Tubebe ID with the Admin role
    in your organisation may call it (403 person_required for an API key, a machine client or an AI
    agent; 403 role_not_permitted for other roles). Every version records who set it and when. While
    connect_spending_caps is off for your organisation (off in both environments) this operation answers
    404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionSpendingCapInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionSpendingCap]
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
    body: ConnectionSpendingCapInput,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionSpendingCap | None:
    """Set, change or remove your monthly Connect spending cap (an Admin, signed in)

     A new version of the cap: the amount in KES (null removes it) and the mode, alert (the default: a
    warning at 80% and at 100%, nothing blocked) or pause (at 100%, new orders, products, stock
    movements and reservations sent through a connection are held with 409 spending_cap_reached; the
    connector sends them again and they go through once each when the cap is raised or removed, the mode
    is set back to alert, or the month ends). Only a person signed in to Tubebe ID with the Admin role
    in your organisation may call it (403 person_required for an API key, a machine client or an AI
    agent; 403 role_not_permitted for other roles). Every version records who set it and when. While
    connect_spending_caps is off for your organisation (off in both environments) this operation answers
    404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionSpendingCapInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionSpendingCap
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
    body: ConnectionSpendingCapInput,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConnectionSpendingCap]:
    """Set, change or remove your monthly Connect spending cap (an Admin, signed in)

     A new version of the cap: the amount in KES (null removes it) and the mode, alert (the default: a
    warning at 80% and at 100%, nothing blocked) or pause (at 100%, new orders, products, stock
    movements and reservations sent through a connection are held with 409 spending_cap_reached; the
    connector sends them again and they go through once each when the cap is raised or removed, the mode
    is set back to alert, or the month ends). Only a person signed in to Tubebe ID with the Admin role
    in your organisation may call it (403 person_required for an API key, a machine client or an AI
    agent; 403 role_not_permitted for other roles). Every version records who set it and when. While
    connect_spending_caps is off for your organisation (off in both environments) this operation answers
    404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionSpendingCapInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConnectionSpendingCap]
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
    body: ConnectionSpendingCapInput,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConnectionSpendingCap | None:
    """Set, change or remove your monthly Connect spending cap (an Admin, signed in)

     A new version of the cap: the amount in KES (null removes it) and the mode, alert (the default: a
    warning at 80% and at 100%, nothing blocked) or pause (at 100%, new orders, products, stock
    movements and reservations sent through a connection are held with 409 spending_cap_reached; the
    connector sends them again and they go through once each when the cap is raised or removed, the mode
    is set back to alert, or the month ends). Only a person signed in to Tubebe ID with the Admin role
    in your organisation may call it (403 person_required for an API key, a machine client or an AI
    agent; 403 role_not_permitted for other roles). Every version records who set it and when. While
    connect_spending_caps is off for your organisation (off in both environments) this operation answers
    404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConnectionSpendingCapInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConnectionSpendingCap
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
