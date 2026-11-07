# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.invoice_list import InvoiceList
from ...models.list_invoices_role import ListInvoicesRole
from ...models.list_invoices_sort import ListInvoicesSort
from ...models.list_invoices_status import (
    ListInvoicesStatus,
)
from ...models.list_invoices_status_in_item import (
    ListInvoicesStatusInItem,
)
from ...models.list_invoices_type import ListInvoicesType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListInvoicesStatus | Unset = UNSET,
    status_in: list[ListInvoicesStatusInItem] | Unset = UNSET,
    role: ListInvoicesRole | Unset = UNSET,
    type_: ListInvoicesType | Unset = UNSET,
    q: str | Unset = UNSET,
    counterparty: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    updated_after: datetime.datetime | Unset = UNSET,
    updated_before: datetime.datetime | Unset = UNSET,
    amount_min: str | Unset = UNSET,
    amount_max: str | Unset = UNSET,
    currency: str | Unset = UNSET,
    due_from: datetime.date | Unset = UNSET,
    due_to: datetime.date | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    sort: ListInvoicesSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_status_in: list[str] | Unset = UNSET
    if not isinstance(status_in, Unset):
        json_status_in = []
        for status_in_item_data in status_in:
            status_in_item: str = status_in_item_data
            json_status_in.append(status_in_item)

    params["status_in"] = json_status_in

    json_role: str | Unset = UNSET
    if not isinstance(role, Unset):
        json_role = role

    params["role"] = json_role

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_

    params["type"] = json_type_

    params["q"] = q

    params["counterparty"] = counterparty

    json_created_after: str | Unset = UNSET
    if not isinstance(created_after, Unset):
        json_created_after = created_after.isoformat()
    params["created_after"] = json_created_after

    json_created_before: str | Unset = UNSET
    if not isinstance(created_before, Unset):
        json_created_before = created_before.isoformat()
    params["created_before"] = json_created_before

    json_updated_after: str | Unset = UNSET
    if not isinstance(updated_after, Unset):
        json_updated_after = updated_after.isoformat()
    params["updated_after"] = json_updated_after

    json_updated_before: str | Unset = UNSET
    if not isinstance(updated_before, Unset):
        json_updated_before = updated_before.isoformat()
    params["updated_before"] = json_updated_before

    params["amount_min"] = amount_min

    params["amount_max"] = amount_max

    params["currency"] = currency

    json_due_from: str | Unset = UNSET
    if not isinstance(due_from, Unset):
        json_due_from = due_from.isoformat()
    params["due_from"] = json_due_from

    json_due_to: str | Unset = UNSET
    if not isinstance(due_to, Unset):
        json_due_to = due_to.isoformat()
    params["due_to"] = json_due_to

    params["overdue"] = overdue

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/invoices",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> InvoiceList | None:
    if response.status_code == 200:
        response_200 = InvoiceList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[InvoiceList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListInvoicesStatus | Unset = UNSET,
    status_in: list[ListInvoicesStatusInItem] | Unset = UNSET,
    role: ListInvoicesRole | Unset = UNSET,
    type_: ListInvoicesType | Unset = UNSET,
    q: str | Unset = UNSET,
    counterparty: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    updated_after: datetime.datetime | Unset = UNSET,
    updated_before: datetime.datetime | Unset = UNSET,
    amount_min: str | Unset = UNSET,
    amount_max: str | Unset = UNSET,
    currency: str | Unset = UNSET,
    due_from: datetime.date | Unset = UNSET,
    due_to: datetime.date | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    sort: ListInvoicesSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[InvoiceList]:
    """Invoices you issued or received

     Filters combine (all must hold). Each invoice carries its seller and buyer by name (`seller`,
    `buyer`). Without `sort` the list is in ID order, oldest first, as before.

    Args:
        status (ListInvoicesStatus | Unset):
        status_in (list[ListInvoicesStatusInItem] | Unset):
        role (ListInvoicesRole | Unset):
        type_ (ListInvoicesType | Unset):
        q (str | Unset):
        counterparty (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        updated_after (datetime.datetime | Unset):
        updated_before (datetime.datetime | Unset):
        amount_min (str | Unset):
        amount_max (str | Unset):
        currency (str | Unset):
        due_from (datetime.date | Unset):
        due_to (datetime.date | Unset):
        overdue (bool | Unset):
        sort (ListInvoicesSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvoiceList]
    """

    kwargs = _get_kwargs(
        status=status,
        status_in=status_in,
        role=role,
        type_=type_,
        q=q,
        counterparty=counterparty,
        created_after=created_after,
        created_before=created_before,
        updated_after=updated_after,
        updated_before=updated_before,
        amount_min=amount_min,
        amount_max=amount_max,
        currency=currency,
        due_from=due_from,
        due_to=due_to,
        overdue=overdue,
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
    status: ListInvoicesStatus | Unset = UNSET,
    status_in: list[ListInvoicesStatusInItem] | Unset = UNSET,
    role: ListInvoicesRole | Unset = UNSET,
    type_: ListInvoicesType | Unset = UNSET,
    q: str | Unset = UNSET,
    counterparty: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    updated_after: datetime.datetime | Unset = UNSET,
    updated_before: datetime.datetime | Unset = UNSET,
    amount_min: str | Unset = UNSET,
    amount_max: str | Unset = UNSET,
    currency: str | Unset = UNSET,
    due_from: datetime.date | Unset = UNSET,
    due_to: datetime.date | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    sort: ListInvoicesSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> InvoiceList | None:
    """Invoices you issued or received

     Filters combine (all must hold). Each invoice carries its seller and buyer by name (`seller`,
    `buyer`). Without `sort` the list is in ID order, oldest first, as before.

    Args:
        status (ListInvoicesStatus | Unset):
        status_in (list[ListInvoicesStatusInItem] | Unset):
        role (ListInvoicesRole | Unset):
        type_ (ListInvoicesType | Unset):
        q (str | Unset):
        counterparty (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        updated_after (datetime.datetime | Unset):
        updated_before (datetime.datetime | Unset):
        amount_min (str | Unset):
        amount_max (str | Unset):
        currency (str | Unset):
        due_from (datetime.date | Unset):
        due_to (datetime.date | Unset):
        overdue (bool | Unset):
        sort (ListInvoicesSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvoiceList
    """

    return sync_detailed(
        client=client,
        status=status,
        status_in=status_in,
        role=role,
        type_=type_,
        q=q,
        counterparty=counterparty,
        created_after=created_after,
        created_before=created_before,
        updated_after=updated_after,
        updated_before=updated_before,
        amount_min=amount_min,
        amount_max=amount_max,
        currency=currency,
        due_from=due_from,
        due_to=due_to,
        overdue=overdue,
        sort=sort,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListInvoicesStatus | Unset = UNSET,
    status_in: list[ListInvoicesStatusInItem] | Unset = UNSET,
    role: ListInvoicesRole | Unset = UNSET,
    type_: ListInvoicesType | Unset = UNSET,
    q: str | Unset = UNSET,
    counterparty: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    updated_after: datetime.datetime | Unset = UNSET,
    updated_before: datetime.datetime | Unset = UNSET,
    amount_min: str | Unset = UNSET,
    amount_max: str | Unset = UNSET,
    currency: str | Unset = UNSET,
    due_from: datetime.date | Unset = UNSET,
    due_to: datetime.date | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    sort: ListInvoicesSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[InvoiceList]:
    """Invoices you issued or received

     Filters combine (all must hold). Each invoice carries its seller and buyer by name (`seller`,
    `buyer`). Without `sort` the list is in ID order, oldest first, as before.

    Args:
        status (ListInvoicesStatus | Unset):
        status_in (list[ListInvoicesStatusInItem] | Unset):
        role (ListInvoicesRole | Unset):
        type_ (ListInvoicesType | Unset):
        q (str | Unset):
        counterparty (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        updated_after (datetime.datetime | Unset):
        updated_before (datetime.datetime | Unset):
        amount_min (str | Unset):
        amount_max (str | Unset):
        currency (str | Unset):
        due_from (datetime.date | Unset):
        due_to (datetime.date | Unset):
        overdue (bool | Unset):
        sort (ListInvoicesSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvoiceList]
    """

    kwargs = _get_kwargs(
        status=status,
        status_in=status_in,
        role=role,
        type_=type_,
        q=q,
        counterparty=counterparty,
        created_after=created_after,
        created_before=created_before,
        updated_after=updated_after,
        updated_before=updated_before,
        amount_min=amount_min,
        amount_max=amount_max,
        currency=currency,
        due_from=due_from,
        due_to=due_to,
        overdue=overdue,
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
    status: ListInvoicesStatus | Unset = UNSET,
    status_in: list[ListInvoicesStatusInItem] | Unset = UNSET,
    role: ListInvoicesRole | Unset = UNSET,
    type_: ListInvoicesType | Unset = UNSET,
    q: str | Unset = UNSET,
    counterparty: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    updated_after: datetime.datetime | Unset = UNSET,
    updated_before: datetime.datetime | Unset = UNSET,
    amount_min: str | Unset = UNSET,
    amount_max: str | Unset = UNSET,
    currency: str | Unset = UNSET,
    due_from: datetime.date | Unset = UNSET,
    due_to: datetime.date | Unset = UNSET,
    overdue: bool | Unset = UNSET,
    sort: ListInvoicesSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> InvoiceList | None:
    """Invoices you issued or received

     Filters combine (all must hold). Each invoice carries its seller and buyer by name (`seller`,
    `buyer`). Without `sort` the list is in ID order, oldest first, as before.

    Args:
        status (ListInvoicesStatus | Unset):
        status_in (list[ListInvoicesStatusInItem] | Unset):
        role (ListInvoicesRole | Unset):
        type_ (ListInvoicesType | Unset):
        q (str | Unset):
        counterparty (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        updated_after (datetime.datetime | Unset):
        updated_before (datetime.datetime | Unset):
        amount_min (str | Unset):
        amount_max (str | Unset):
        currency (str | Unset):
        due_from (datetime.date | Unset):
        due_to (datetime.date | Unset):
        overdue (bool | Unset):
        sort (ListInvoicesSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvoiceList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            status_in=status_in,
            role=role,
            type_=type_,
            q=q,
            counterparty=counterparty,
            created_after=created_after,
            created_before=created_before,
            updated_after=updated_after,
            updated_before=updated_before,
            amount_min=amount_min,
            amount_max=amount_max,
            currency=currency,
            due_from=due_from,
            due_to=due_to,
            overdue=overdue,
            sort=sort,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
