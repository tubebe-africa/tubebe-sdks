# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.project_brief_list import ProjectBriefList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/connection-project-briefs",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProjectBriefList | None:
    if response.status_code == 200:
        response_200 = ProjectBriefList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ProjectBriefList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[ProjectBriefList]:
    """Your project briefs for implementation partners, newest first

     The briefs your organisation wrote, with their consent and where each stands. An Admin signed in to
    Tubebe ID only (403 person_required for an API key, a machine client or an AI agent; 403
    role_not_permitted for other roles). While connect_project_briefs is off for your organisation (off
    in both environments) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectBriefList]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> ProjectBriefList | None:
    """Your project briefs for implementation partners, newest first

     The briefs your organisation wrote, with their consent and where each stands. An Admin signed in to
    Tubebe ID only (403 person_required for an API key, a machine client or an AI agent; 403
    role_not_permitted for other roles). While connect_project_briefs is off for your organisation (off
    in both environments) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectBriefList
    """

    return sync_detailed(
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[ProjectBriefList]:
    """Your project briefs for implementation partners, newest first

     The briefs your organisation wrote, with their consent and where each stands. An Admin signed in to
    Tubebe ID only (403 person_required for an API key, a machine client or an AI agent; 403
    role_not_permitted for other roles). While connect_project_briefs is off for your organisation (off
    in both environments) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectBriefList]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> ProjectBriefList | None:
    """Your project briefs for implementation partners, newest first

     The briefs your organisation wrote, with their consent and where each stands. An Admin signed in to
    Tubebe ID only (403 person_required for an API key, a machine client or an AI agent; 403
    role_not_permitted for other roles). While connect_project_briefs is off for your organisation (off
    in both environments) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectBriefList
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
