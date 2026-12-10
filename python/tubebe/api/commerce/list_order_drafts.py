# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_order_drafts_sort import (
    ListOrderDraftsSort,
)
from ...models.list_order_drafts_state import (
    ListOrderDraftsState,
)
from ...models.order_draft_list import OrderDraftList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    state: ListOrderDraftsState | Unset = "open",
    location_id: str | Unset = UNSET,
    sort: ListOrderDraftsSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state

    params["state"] = json_state

    params["location_id"] = location_id

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/order-drafts",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> OrderDraftList | None:
    if response.status_code == 200:
        response_200 = OrderDraftList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[OrderDraftList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    state: ListOrderDraftsState | Unset = "open",
    location_id: str | Unset = UNSET,
    sort: ListOrderDraftsSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[OrderDraftList]:
    """Your saved order drafts

     The drafts of your organisation in one state: open unless `state` says otherwise. A draft belongs to
    the business, not to one person: every member who may read orders sees every draft, with who started
    it and who last changed it. A supplier never sees a draft. Without `sort` the list is in ID order,
    oldest first; with `sort=-updated_at` the draft changed last comes first. An open draft that has
    passed `expires_at` is reported as `expired`. While order_drafts is off for your organisation
    (sandbox on, production off) this operation answers 404 exactly as an unknown path (text, not a
    problem).

    Args:
        state (ListOrderDraftsState | Unset):  Default: 'open'.
        location_id (str | Unset):
        sort (ListOrderDraftsSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrderDraftList]
    """

    kwargs = _get_kwargs(
        state=state,
        location_id=location_id,
        sort=sort,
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
    state: ListOrderDraftsState | Unset = "open",
    location_id: str | Unset = UNSET,
    sort: ListOrderDraftsSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> OrderDraftList | None:
    """Your saved order drafts

     The drafts of your organisation in one state: open unless `state` says otherwise. A draft belongs to
    the business, not to one person: every member who may read orders sees every draft, with who started
    it and who last changed it. A supplier never sees a draft. Without `sort` the list is in ID order,
    oldest first; with `sort=-updated_at` the draft changed last comes first. An open draft that has
    passed `expires_at` is reported as `expired`. While order_drafts is off for your organisation
    (sandbox on, production off) this operation answers 404 exactly as an unknown path (text, not a
    problem).

    Args:
        state (ListOrderDraftsState | Unset):  Default: 'open'.
        location_id (str | Unset):
        sort (ListOrderDraftsSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrderDraftList
    """

    return sync_detailed(
        client=client,
        state=state,
        location_id=location_id,
        sort=sort,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    state: ListOrderDraftsState | Unset = "open",
    location_id: str | Unset = UNSET,
    sort: ListOrderDraftsSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[OrderDraftList]:
    """Your saved order drafts

     The drafts of your organisation in one state: open unless `state` says otherwise. A draft belongs to
    the business, not to one person: every member who may read orders sees every draft, with who started
    it and who last changed it. A supplier never sees a draft. Without `sort` the list is in ID order,
    oldest first; with `sort=-updated_at` the draft changed last comes first. An open draft that has
    passed `expires_at` is reported as `expired`. While order_drafts is off for your organisation
    (sandbox on, production off) this operation answers 404 exactly as an unknown path (text, not a
    problem).

    Args:
        state (ListOrderDraftsState | Unset):  Default: 'open'.
        location_id (str | Unset):
        sort (ListOrderDraftsSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrderDraftList]
    """

    kwargs = _get_kwargs(
        state=state,
        location_id=location_id,
        sort=sort,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    state: ListOrderDraftsState | Unset = "open",
    location_id: str | Unset = UNSET,
    sort: ListOrderDraftsSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> OrderDraftList | None:
    """Your saved order drafts

     The drafts of your organisation in one state: open unless `state` says otherwise. A draft belongs to
    the business, not to one person: every member who may read orders sees every draft, with who started
    it and who last changed it. A supplier never sees a draft. Without `sort` the list is in ID order,
    oldest first; with `sort=-updated_at` the draft changed last comes first. An open draft that has
    passed `expires_at` is reported as `expired`. While order_drafts is off for your organisation
    (sandbox on, production off) this operation answers 404 exactly as an unknown path (text, not a
    problem).

    Args:
        state (ListOrderDraftsState | Unset):  Default: 'open'.
        location_id (str | Unset):
        sort (ListOrderDraftsSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrderDraftList
    """

    return (
        await asyncio_detailed(
            client=client,
            state=state,
            location_id=location_id,
            sort=sort,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
