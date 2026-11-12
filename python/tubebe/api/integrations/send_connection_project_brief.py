# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.project_brief import ProjectBrief
from ...models.project_brief_send import ProjectBriefSend
from ...types import UNSET, Response, Unset


def _get_kwargs(
    brief_id: str,
    *,
    body: ProjectBriefSend,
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
        "url": "/connection-project-briefs/{brief_id}/send".format(
            brief_id=quote(str(brief_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProjectBrief | None:
    if response.status_code == 200:
        response_200 = ProjectBrief.from_dict(response.json())

        return response_200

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
    brief_id: str,
    *,
    client: AuthenticatedClient,
    body: ProjectBriefSend,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ProjectBrief]:
    """Give consent and send a draft brief to the partner you chose

     Your consent to the draft's consent.statement, by its SHA-256 (422 consent.statement_sha256
    not_the_current_statement when it is not the statement the draft shows now). Only then does the
    partner get its copy, holding only what the statement names: your organisation's name, the brief and
    the named contact. The listing must still be listed (422 partner.listing_id no_longer_listed). 409
    invalid_transition when the brief is not a draft. An Admin signed in to Tubebe ID only. While
    connect_project_briefs is off for your organisation (off in both environments) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        brief_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ProjectBriefSend):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectBrief]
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
    body: ProjectBriefSend,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ProjectBrief | None:
    """Give consent and send a draft brief to the partner you chose

     Your consent to the draft's consent.statement, by its SHA-256 (422 consent.statement_sha256
    not_the_current_statement when it is not the statement the draft shows now). Only then does the
    partner get its copy, holding only what the statement names: your organisation's name, the brief and
    the named contact. The listing must still be listed (422 partner.listing_id no_longer_listed). 409
    invalid_transition when the brief is not a draft. An Admin signed in to Tubebe ID only. While
    connect_project_briefs is off for your organisation (off in both environments) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        brief_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ProjectBriefSend):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectBrief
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
    body: ProjectBriefSend,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ProjectBrief]:
    """Give consent and send a draft brief to the partner you chose

     Your consent to the draft's consent.statement, by its SHA-256 (422 consent.statement_sha256
    not_the_current_statement when it is not the statement the draft shows now). Only then does the
    partner get its copy, holding only what the statement names: your organisation's name, the brief and
    the named contact. The listing must still be listed (422 partner.listing_id no_longer_listed). 409
    invalid_transition when the brief is not a draft. An Admin signed in to Tubebe ID only. While
    connect_project_briefs is off for your organisation (off in both environments) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        brief_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ProjectBriefSend):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProjectBrief]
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
    body: ProjectBriefSend,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ProjectBrief | None:
    """Give consent and send a draft brief to the partner you chose

     Your consent to the draft's consent.statement, by its SHA-256 (422 consent.statement_sha256
    not_the_current_statement when it is not the statement the draft shows now). Only then does the
    partner get its copy, holding only what the statement names: your organisation's name, the brief and
    the named contact. The listing must still be listed (422 partner.listing_id no_longer_listed). 409
    invalid_transition when the brief is not a draft. An Admin signed in to Tubebe ID only. While
    connect_project_briefs is off for your organisation (off in both environments) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        brief_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ProjectBriefSend):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProjectBrief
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
