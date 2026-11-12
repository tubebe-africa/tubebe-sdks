# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.project_brief import ProjectBrief
from ...models.project_brief_create import ProjectBriefCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ProjectBriefCreate,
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
        "url": "/connection-project-briefs",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProjectBrief | None:
    if response.status_code == 201:
        response_201 = ProjectBrief.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ProjectBrief]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ProjectBriefCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ProjectBrief]:
    """Write a project brief for an implementation partner (a draft; nothing is shared)

     The system to connect (a catalogued connector, or "other" with its name), what you want synced, the
    timeline, one contact, and an implementation partner listed in the Partner Directory (an
    implementation_service listing the directory shows; 422 listing_id
    not_a_listed_implementation_partner otherwise). The draft shares nothing: its consent.statement says
    who would receive it and exactly what. An Admin signed in to Tubebe ID only. While
    connect_project_briefs is off for your organisation (off in both environments) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ProjectBriefCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectBrief]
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
    body: ProjectBriefCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ProjectBrief | None:
    """Write a project brief for an implementation partner (a draft; nothing is shared)

     The system to connect (a catalogued connector, or "other" with its name), what you want synced, the
    timeline, one contact, and an implementation partner listed in the Partner Directory (an
    implementation_service listing the directory shows; 422 listing_id
    not_a_listed_implementation_partner otherwise). The draft shares nothing: its consent.statement says
    who would receive it and exactly what. An Admin signed in to Tubebe ID only. While
    connect_project_briefs is off for your organisation (off in both environments) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ProjectBriefCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectBrief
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
    body: ProjectBriefCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ProjectBrief]:
    """Write a project brief for an implementation partner (a draft; nothing is shared)

     The system to connect (a catalogued connector, or "other" with its name), what you want synced, the
    timeline, one contact, and an implementation partner listed in the Partner Directory (an
    implementation_service listing the directory shows; 422 listing_id
    not_a_listed_implementation_partner otherwise). The draft shares nothing: its consent.statement says
    who would receive it and exactly what. An Admin signed in to Tubebe ID only. While
    connect_project_briefs is off for your organisation (off in both environments) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ProjectBriefCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectBrief]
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
    body: ProjectBriefCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ProjectBrief | None:
    """Write a project brief for an implementation partner (a draft; nothing is shared)

     The system to connect (a catalogued connector, or "other" with its name), what you want synced, the
    timeline, one contact, and an implementation partner listed in the Partner Directory (an
    implementation_service listing the directory shows; 422 listing_id
    not_a_listed_implementation_partner otherwise). The draft shares nothing: its consent.statement says
    who would receive it and exactly what. An Admin signed in to Tubebe ID only. While
    connect_project_briefs is off for your organisation (off in both environments) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ProjectBriefCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectBrief
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
