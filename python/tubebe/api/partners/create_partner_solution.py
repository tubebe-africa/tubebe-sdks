# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.solution import Solution
from ...models.solution_create import SolutionCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SolutionCreate,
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
        "url": "/partner/solutions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Solution | None:
    if response.status_code == 201:
        response_201 = Solution.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Solution]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SolutionCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Solution]:
    """Register a solution your organisation publishes

     Administrators signed in as a person only (403 person_required for a machine client or an AI agent);
    an active partner profile (403 profile_not_active). While partner_programme_enabled is off this
    operation answers 404 exactly as an unknown path (text, not a problem), before any authentication or
    database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SolutionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Solution]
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
    body: SolutionCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Solution | None:
    """Register a solution your organisation publishes

     Administrators signed in as a person only (403 person_required for a machine client or an AI agent);
    an active partner profile (403 profile_not_active). While partner_programme_enabled is off this
    operation answers 404 exactly as an unknown path (text, not a problem), before any authentication or
    database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SolutionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Solution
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
    body: SolutionCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Solution]:
    """Register a solution your organisation publishes

     Administrators signed in as a person only (403 person_required for a machine client or an AI agent);
    an active partner profile (403 profile_not_active). While partner_programme_enabled is off this
    operation answers 404 exactly as an unknown path (text, not a problem), before any authentication or
    database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SolutionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Solution]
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
    body: SolutionCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Solution | None:
    """Register a solution your organisation publishes

     Administrators signed in as a person only (403 person_required for a machine client or an AI agent);
    an active partner profile (403 profile_not_active). While partner_programme_enabled is off this
    operation answers 404 exactly as an unknown path (text, not a problem), before any authentication or
    database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (SolutionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Solution
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
