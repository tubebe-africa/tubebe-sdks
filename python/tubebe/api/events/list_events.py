# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.event_list import EventList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    type_: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["type"] = type_

    params["subject"] = subject

    params["trade_id"] = trade_id

    json_created_after: str | Unset = UNSET
    if not isinstance(created_after, Unset):
        json_created_after = created_after.isoformat()
    params["created_after"] = json_created_after

    json_created_before: str | Unset = UNSET
    if not isinstance(created_before, Unset):
        json_created_before = created_before.isoformat()
    params["created_before"] = json_created_before

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/events",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EventList | None:
    if response.status_code == 200:
        response_200 = EventList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EventList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    type_: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EventList]:
    """The event log addressed to your organisation (replay by time or cursor, up to 90 days)

     The ordered, replayable log: at least once, deduplicate on `id`. Events come in commit-safe order
    (the order their transactions began): a page never ends after an event whose transaction began
    before one still running, so an event that commits late is never skipped. Such an event becomes
    visible once the older transactions finish, normally within milliseconds; a page waits up to a
    second for them, then ends before them. `next_cursor` is the position after the last event returned
    (or the cursor you sent, when none was), so keep it and ask again to tail the log; `has_more` says
    whether more events are ready now. The cursor is opaque. A cursor made from an event ID (base64url
    of `evt_…`, the format before 2026-10-25) is still accepted and means "after that event". Only the
    events of objects your credential can read are listed: an `order.*` event needs `orders:read`, an
    `invoice.*` event `invoices:read`, and so on (the read scope of the event's object, the part of
    `type` before the first dot). Pages and cursors are over those events only, with no gaps; withheld
    events leave no trace in the page or the cursor.

    Args:
        type_ (str | Unset):
        subject (str | Unset):
        trade_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EventList]
    """

    kwargs = _get_kwargs(
        type_=type_,
        subject=subject,
        trade_id=trade_id,
        created_after=created_after,
        created_before=created_before,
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
    type_: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EventList | None:
    """The event log addressed to your organisation (replay by time or cursor, up to 90 days)

     The ordered, replayable log: at least once, deduplicate on `id`. Events come in commit-safe order
    (the order their transactions began): a page never ends after an event whose transaction began
    before one still running, so an event that commits late is never skipped. Such an event becomes
    visible once the older transactions finish, normally within milliseconds; a page waits up to a
    second for them, then ends before them. `next_cursor` is the position after the last event returned
    (or the cursor you sent, when none was), so keep it and ask again to tail the log; `has_more` says
    whether more events are ready now. The cursor is opaque. A cursor made from an event ID (base64url
    of `evt_…`, the format before 2026-10-25) is still accepted and means "after that event". Only the
    events of objects your credential can read are listed: an `order.*` event needs `orders:read`, an
    `invoice.*` event `invoices:read`, and so on (the read scope of the event's object, the part of
    `type` before the first dot). Pages and cursors are over those events only, with no gaps; withheld
    events leave no trace in the page or the cursor.

    Args:
        type_ (str | Unset):
        subject (str | Unset):
        trade_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EventList
    """

    return sync_detailed(
        client=client,
        type_=type_,
        subject=subject,
        trade_id=trade_id,
        created_after=created_after,
        created_before=created_before,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    type_: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EventList]:
    """The event log addressed to your organisation (replay by time or cursor, up to 90 days)

     The ordered, replayable log: at least once, deduplicate on `id`. Events come in commit-safe order
    (the order their transactions began): a page never ends after an event whose transaction began
    before one still running, so an event that commits late is never skipped. Such an event becomes
    visible once the older transactions finish, normally within milliseconds; a page waits up to a
    second for them, then ends before them. `next_cursor` is the position after the last event returned
    (or the cursor you sent, when none was), so keep it and ask again to tail the log; `has_more` says
    whether more events are ready now. The cursor is opaque. A cursor made from an event ID (base64url
    of `evt_…`, the format before 2026-10-25) is still accepted and means "after that event". Only the
    events of objects your credential can read are listed: an `order.*` event needs `orders:read`, an
    `invoice.*` event `invoices:read`, and so on (the read scope of the event's object, the part of
    `type` before the first dot). Pages and cursors are over those events only, with no gaps; withheld
    events leave no trace in the page or the cursor.

    Args:
        type_ (str | Unset):
        subject (str | Unset):
        trade_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EventList]
    """

    kwargs = _get_kwargs(
        type_=type_,
        subject=subject,
        trade_id=trade_id,
        created_after=created_after,
        created_before=created_before,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    type_: str | Unset = UNSET,
    subject: str | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EventList | None:
    """The event log addressed to your organisation (replay by time or cursor, up to 90 days)

     The ordered, replayable log: at least once, deduplicate on `id`. Events come in commit-safe order
    (the order their transactions began): a page never ends after an event whose transaction began
    before one still running, so an event that commits late is never skipped. Such an event becomes
    visible once the older transactions finish, normally within milliseconds; a page waits up to a
    second for them, then ends before them. `next_cursor` is the position after the last event returned
    (or the cursor you sent, when none was), so keep it and ask again to tail the log; `has_more` says
    whether more events are ready now. The cursor is opaque. A cursor made from an event ID (base64url
    of `evt_…`, the format before 2026-10-25) is still accepted and means "after that event". Only the
    events of objects your credential can read are listed: an `order.*` event needs `orders:read`, an
    `invoice.*` event `invoices:read`, and so on (the read scope of the event's object, the part of
    `type` before the first dot). Pages and cursors are over those events only, with no gaps; withheld
    events leave no trace in the page or the cursor.

    Args:
        type_ (str | Unset):
        subject (str | Unset):
        trade_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EventList
    """

    return (
        await asyncio_detailed(
            client=client,
            type_=type_,
            subject=subject,
            trade_id=trade_id,
            created_after=created_after,
            created_before=created_before,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
