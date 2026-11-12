# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.partner_project_brief import PartnerProjectBrief
from ...models.partner_project_brief_decline import PartnerProjectBriefDecline
from ...types import UNSET, Response, Unset


def _get_kwargs(
    brief_id: str,
    *,
    body: PartnerProjectBriefDecline,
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
        "url": "/partner/project-briefs/{brief_id}/decline".format(
            brief_id=quote(str(brief_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PartnerProjectBrief | None:
    if response.status_code == 200:
        response_200 = PartnerProjectBrief.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PartnerProjectBrief]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    brief_id: str,
    *,
    client: AuthenticatedClient,
    body: PartnerProjectBriefDecline,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PartnerProjectBrief]:
    """Decline a project brief (its content is erased from your copy)

     An optional reason the customer sees. The brief's content and contact are erased from your copy. 409
    invalid_transition when it was already accepted or declined. Administrators signed in as a person
    only (403 person_required for a machine client or an AI agent). While partner_programme_enabled is
    off this operation answers 404 exactly as an unknown path (text, not a problem), before any
    authentication or database call; so does it while connect_project_briefs is off for your
    organisation (off in both environments).

    Args:
        brief_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PartnerProjectBriefDecline):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PartnerProjectBrief]
    """

    kwargs = _get_kwargs(
        brief_id=brief_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    brief_id: str,
    *,
    client: AuthenticatedClient,
    body: PartnerProjectBriefDecline,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PartnerProjectBrief | None:
    """Decline a project brief (its content is erased from your copy)

     An optional reason the customer sees. The brief's content and contact are erased from your copy. 409
    invalid_transition when it was already accepted or declined. Administrators signed in as a person
    only (403 person_required for a machine client or an AI agent). While partner_programme_enabled is
    off this operation answers 404 exactly as an unknown path (text, not a problem), before any
    authentication or database call; so does it while connect_project_briefs is off for your
    organisation (off in both environments).

    Args:
        brief_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PartnerProjectBriefDecline):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PartnerProjectBrief
    """

    return sync_detailed(
        brief_id=brief_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    brief_id: str,
    *,
    client: AuthenticatedClient,
    body: PartnerProjectBriefDecline,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PartnerProjectBrief]:
    """Decline a project brief (its content is erased from your copy)

     An optional reason the customer sees. The brief's content and contact are erased from your copy. 409
    invalid_transition when it was already accepted or declined. Administrators signed in as a person
    only (403 person_required for a machine client or an AI agent). While partner_programme_enabled is
    off this operation answers 404 exactly as an unknown path (text, not a problem), before any
    authentication or database call; so does it while connect_project_briefs is off for your
    organisation (off in both environments).

    Args:
        brief_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PartnerProjectBriefDecline):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PartnerProjectBrief]
    """

    kwargs = _get_kwargs(
        brief_id=brief_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    brief_id: str,
    *,
    client: AuthenticatedClient,
    body: PartnerProjectBriefDecline,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PartnerProjectBrief | None:
    """Decline a project brief (its content is erased from your copy)

     An optional reason the customer sees. The brief's content and contact are erased from your copy. 409
    invalid_transition when it was already accepted or declined. Administrators signed in as a person
    only (403 person_required for a machine client or an AI agent). While partner_programme_enabled is
    off this operation answers 404 exactly as an unknown path (text, not a problem), before any
    authentication or database call; so does it while connect_project_briefs is off for your
    organisation (off in both environments).

    Args:
        brief_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (PartnerProjectBriefDecline):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PartnerProjectBrief
    """

    return (
        await asyncio_detailed(
            brief_id=brief_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
