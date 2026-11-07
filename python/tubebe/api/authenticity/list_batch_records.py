# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.batch_record_list import BatchRecordList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    gtin: str | Unset = UNSET,
    batch: str | Unset = UNSET,
    occurred_after: datetime.datetime | Unset = UNSET,
    occurred_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["gtin"] = gtin

    params["batch"] = batch

    json_occurred_after: str | Unset = UNSET
    if not isinstance(occurred_after, Unset):
        json_occurred_after = occurred_after.isoformat()
    params["occurred_after"] = json_occurred_after

    json_occurred_before: str | Unset = UNSET
    if not isinstance(occurred_before, Unset):
        json_occurred_before = occurred_before.isoformat()
    params["occurred_before"] = json_occurred_before

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/batch-records",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BatchRecordList | None:
    if response.status_code == 200:
        response_200 = BatchRecordList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BatchRecordList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    gtin: str | Unset = UNSET,
    batch: str | Unset = UNSET,
    occurred_after: datetime.datetime | Unset = UNSET,
    occurred_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[BatchRecordList]:
    """Your batch-level records of every movement of goods (the PPB batch-level export)

     Everything of yours that carries a batch, in one list by time: stock movements; despatch lines of
    the shipments you shipped, carried or received (when dispatched); delivery lines of their completed
    deliveries; and, as a brand owner, your commissionings. Ordered by occurred_at, then id. Only your
    own records: nothing of another participant's beyond what you share with it (the shipments and
    deliveries you are party to). recall_id is set when the batch is under an active recall.

    Args:
        gtin (str | Unset):
        batch (str | Unset):
        occurred_after (datetime.datetime | Unset):
        occurred_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchRecordList]
    """

    kwargs = _get_kwargs(
        gtin=gtin,
        batch=batch,
        occurred_after=occurred_after,
        occurred_before=occurred_before,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    gtin: str | Unset = UNSET,
    batch: str | Unset = UNSET,
    occurred_after: datetime.datetime | Unset = UNSET,
    occurred_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> BatchRecordList | None:
    """Your batch-level records of every movement of goods (the PPB batch-level export)

     Everything of yours that carries a batch, in one list by time: stock movements; despatch lines of
    the shipments you shipped, carried or received (when dispatched); delivery lines of their completed
    deliveries; and, as a brand owner, your commissionings. Ordered by occurred_at, then id. Only your
    own records: nothing of another participant's beyond what you share with it (the shipments and
    deliveries you are party to). recall_id is set when the batch is under an active recall.

    Args:
        gtin (str | Unset):
        batch (str | Unset):
        occurred_after (datetime.datetime | Unset):
        occurred_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchRecordList
    """

    return sync_detailed(
        client=client,
        gtin=gtin,
        batch=batch,
        occurred_after=occurred_after,
        occurred_before=occurred_before,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    gtin: str | Unset = UNSET,
    batch: str | Unset = UNSET,
    occurred_after: datetime.datetime | Unset = UNSET,
    occurred_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[BatchRecordList]:
    """Your batch-level records of every movement of goods (the PPB batch-level export)

     Everything of yours that carries a batch, in one list by time: stock movements; despatch lines of
    the shipments you shipped, carried or received (when dispatched); delivery lines of their completed
    deliveries; and, as a brand owner, your commissionings. Ordered by occurred_at, then id. Only your
    own records: nothing of another participant's beyond what you share with it (the shipments and
    deliveries you are party to). recall_id is set when the batch is under an active recall.

    Args:
        gtin (str | Unset):
        batch (str | Unset):
        occurred_after (datetime.datetime | Unset):
        occurred_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchRecordList]
    """

    kwargs = _get_kwargs(
        gtin=gtin,
        batch=batch,
        occurred_after=occurred_after,
        occurred_before=occurred_before,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    gtin: str | Unset = UNSET,
    batch: str | Unset = UNSET,
    occurred_after: datetime.datetime | Unset = UNSET,
    occurred_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> BatchRecordList | None:
    """Your batch-level records of every movement of goods (the PPB batch-level export)

     Everything of yours that carries a batch, in one list by time: stock movements; despatch lines of
    the shipments you shipped, carried or received (when dispatched); delivery lines of their completed
    deliveries; and, as a brand owner, your commissionings. Ordered by occurred_at, then id. Only your
    own records: nothing of another participant's beyond what you share with it (the shipments and
    deliveries you are party to). recall_id is set when the batch is under an active recall.

    Args:
        gtin (str | Unset):
        batch (str | Unset):
        occurred_after (datetime.datetime | Unset):
        occurred_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchRecordList
    """

    return (
        await asyncio_detailed(
            client=client,
            gtin=gtin,
            batch=batch,
            occurred_after=occurred_after,
            occurred_before=occurred_before,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
