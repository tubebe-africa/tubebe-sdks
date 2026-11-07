# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from io import BytesIO
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    file_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/partner/certification-evidence/{file_id}/content".format(
            file_id=quote(str(file_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> File | None:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    file_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[File]:
    """A clean evidence file's bytes, as a download (Digest carries its SHA-256)

     Only a clean file (scanned, no finding) is readable: any other answers 409 evidence_not_clean.
    Always an attachment, with nosniff and a sandboxing CSP: never rendered. 410 erased once retention
    has erased it. While partner_certification_enabled is off for your organisation this operation
    answers 404 exactly as an unknown path.

    Args:
        file_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        file_id=file_id,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    file_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> File | None:
    """A clean evidence file's bytes, as a download (Digest carries its SHA-256)

     Only a clean file (scanned, no finding) is readable: any other answers 409 evidence_not_clean.
    Always an attachment, with nosniff and a sandboxing CSP: never rendered. 410 erased once retention
    has erased it. While partner_certification_enabled is off for your organisation this operation
    answers 404 exactly as an unknown path.

    Args:
        file_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return sync_detailed(
        file_id=file_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    file_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[File]:
    """A clean evidence file's bytes, as a download (Digest carries its SHA-256)

     Only a clean file (scanned, no finding) is readable: any other answers 409 evidence_not_clean.
    Always an attachment, with nosniff and a sandboxing CSP: never rendered. 410 erased once retention
    has erased it. While partner_certification_enabled is off for your organisation this operation
    answers 404 exactly as an unknown path.

    Args:
        file_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        file_id=file_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    file_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> File | None:
    """A clean evidence file's bytes, as a download (Digest carries its SHA-256)

     Only a clean file (scanned, no finding) is readable: any other answers 409 evidence_not_clean.
    Always an attachment, with nosniff and a sandboxing CSP: never rendered. 410 erased once retention
    has erased it. While partner_certification_enabled is off for your organisation this operation
    answers 404 exactly as an unknown path.

    Args:
        file_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return (
        await asyncio_detailed(
            file_id=file_id,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
