# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recall_report import RecallReport
from ...types import UNSET, Response, Unset


def _get_kwargs(
    recall_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/recalls/{recall_id}/report".format(
            recall_id=quote(str(recall_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RecallReport | None:
    if response.status_code == 200:
        response_200 = RecallReport.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RecallReport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    recall_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[RecallReport]:
    """Where a recalled batch went (the brand owner's recall report)

     Only the brand owner that issued the recall (404 for anyone else). The lot's packs by state, the
    pallets and cases holding them, the shipments carrying the batches, and every organisation that
    handled them: what it holds, has quarantined and whether it acknowledged. Organisations you did not
    trade the product with directly appear only in totals (others), never by name or reference. While
    recall_notices_enabled is off this operation answers 404.

    Args:
        recall_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RecallReport]
    """

    kwargs = _get_kwargs(
        recall_id=recall_id,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recall_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> RecallReport | None:
    """Where a recalled batch went (the brand owner's recall report)

     Only the brand owner that issued the recall (404 for anyone else). The lot's packs by state, the
    pallets and cases holding them, the shipments carrying the batches, and every organisation that
    handled them: what it holds, has quarantined and whether it acknowledged. Organisations you did not
    trade the product with directly appear only in totals (others), never by name or reference. While
    recall_notices_enabled is off this operation answers 404.

    Args:
        recall_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RecallReport
    """

    return sync_detailed(
        recall_id=recall_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    recall_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[RecallReport]:
    """Where a recalled batch went (the brand owner's recall report)

     Only the brand owner that issued the recall (404 for anyone else). The lot's packs by state, the
    pallets and cases holding them, the shipments carrying the batches, and every organisation that
    handled them: what it holds, has quarantined and whether it acknowledged. Organisations you did not
    trade the product with directly appear only in totals (others), never by name or reference. While
    recall_notices_enabled is off this operation answers 404.

    Args:
        recall_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RecallReport]
    """

    kwargs = _get_kwargs(
        recall_id=recall_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recall_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> RecallReport | None:
    """Where a recalled batch went (the brand owner's recall report)

     Only the brand owner that issued the recall (404 for anyone else). The lot's packs by state, the
    pallets and cases holding them, the shipments carrying the batches, and every organisation that
    handled them: what it holds, has quarantined and whether it acknowledged. Organisations you did not
    trade the product with directly appear only in totals (others), never by name or reference. While
    recall_notices_enabled is off this operation answers 404.

    Args:
        recall_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RecallReport
    """

    return (
        await asyncio_detailed(
            recall_id=recall_id,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
