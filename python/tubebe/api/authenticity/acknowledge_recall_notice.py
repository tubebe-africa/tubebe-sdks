# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recall_notice import RecallNotice
from ...types import UNSET, Response, Unset


def _get_kwargs(
    notice_id: str,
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
        "url": "/recall-notices/{notice_id}/acknowledge".format(
            notice_id=quote(str(notice_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RecallNotice | None:
    if response.status_code == 200:
        response_200 = RecallNotice.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RecallNotice]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    notice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[RecallNotice]:
    """Confirm your organisation has seen a recall

     A person signed in to the Workspace (403 person_required for an API key or an AI agent). An open
    notice only (409 invalid_state otherwise). A holder's alert stays red while it still holds
    unquarantined stock of the batch.

    Args:
        notice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RecallNotice]
    """

    kwargs = _get_kwargs(
        notice_id=notice_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    notice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> RecallNotice | None:
    """Confirm your organisation has seen a recall

     A person signed in to the Workspace (403 person_required for an API key or an AI agent). An open
    notice only (409 invalid_state otherwise). A holder's alert stays red while it still holds
    unquarantined stock of the batch.

    Args:
        notice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RecallNotice
    """

    return sync_detailed(
        notice_id=notice_id,
        client=client,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    notice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[RecallNotice]:
    """Confirm your organisation has seen a recall

     A person signed in to the Workspace (403 person_required for an API key or an AI agent). An open
    notice only (409 invalid_state otherwise). A holder's alert stays red while it still holds
    unquarantined stock of the batch.

    Args:
        notice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RecallNotice]
    """

    kwargs = _get_kwargs(
        notice_id=notice_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    notice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> RecallNotice | None:
    """Confirm your organisation has seen a recall

     A person signed in to the Workspace (403 person_required for an API key or an AI agent). An open
    notice only (409 invalid_state otherwise). A holder's alert stays red while it still holds
    unquarantined stock of the batch.

    Args:
        notice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RecallNotice
    """

    return (
        await asyncio_detailed(
            notice_id=notice_id,
            client=client,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
