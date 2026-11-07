# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_shipments_role import ListShipmentsRole
from ...models.list_shipments_sort import ListShipmentsSort
from ...models.list_shipments_status import (
    ListShipmentsStatus,
)
from ...models.list_shipments_status_in_item import (
    ListShipmentsStatusInItem,
)
from ...models.shipment_list import ShipmentList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListShipmentsStatus | Unset = UNSET,
    status_in: list[ListShipmentsStatusInItem] | Unset = UNSET,
    role: ListShipmentsRole | Unset = UNSET,
    order_id: str | Unset = UNSET,
    driver_assigned: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    counterparty: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    updated_after: datetime.datetime | Unset = UNSET,
    updated_before: datetime.datetime | Unset = UNSET,
    sort: ListShipmentsSort | Unset = UNSET,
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

    params["order_id"] = order_id

    params["driver_assigned"] = driver_assigned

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

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shipments",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ShipmentList | None:
    if response.status_code == 200:
        response_200 = ShipmentList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ShipmentList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListShipmentsStatus | Unset = UNSET,
    status_in: list[ListShipmentsStatusInItem] | Unset = UNSET,
    role: ListShipmentsRole | Unset = UNSET,
    order_id: str | Unset = UNSET,
    driver_assigned: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    counterparty: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    updated_after: datetime.datetime | Unset = UNSET,
    updated_before: datetime.datetime | Unset = UNSET,
    sort: ListShipmentsSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ShipmentList]:
    """Shipments you ship, carry or receive

     Filters combine (all must hold). Each shipment carries its shipper, carrier and consignee by name.
    Without `sort` the list is in ID order, oldest first, as before. A person whose only access to
    shipments is the driver role sees only the shipments assigned to them (POST /shipments/{id}/assign-
    driver); the same holds for GET /shipments/{id}, its tracking events, GET /deliveries and POST
    /deliveries (another shipment is not found).

    Args:
        status (ListShipmentsStatus | Unset):
        status_in (list[ListShipmentsStatusInItem] | Unset):
        role (ListShipmentsRole | Unset):
        order_id (str | Unset):
        driver_assigned (bool | Unset):
        q (str | Unset):
        counterparty (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        updated_after (datetime.datetime | Unset):
        updated_before (datetime.datetime | Unset):
        sort (ListShipmentsSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ShipmentList]
    """

    kwargs = _get_kwargs(
        status=status,
        status_in=status_in,
        role=role,
        order_id=order_id,
        driver_assigned=driver_assigned,
        q=q,
        counterparty=counterparty,
        created_after=created_after,
        created_before=created_before,
        updated_after=updated_after,
        updated_before=updated_before,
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
    status: ListShipmentsStatus | Unset = UNSET,
    status_in: list[ListShipmentsStatusInItem] | Unset = UNSET,
    role: ListShipmentsRole | Unset = UNSET,
    order_id: str | Unset = UNSET,
    driver_assigned: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    counterparty: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    updated_after: datetime.datetime | Unset = UNSET,
    updated_before: datetime.datetime | Unset = UNSET,
    sort: ListShipmentsSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ShipmentList | None:
    """Shipments you ship, carry or receive

     Filters combine (all must hold). Each shipment carries its shipper, carrier and consignee by name.
    Without `sort` the list is in ID order, oldest first, as before. A person whose only access to
    shipments is the driver role sees only the shipments assigned to them (POST /shipments/{id}/assign-
    driver); the same holds for GET /shipments/{id}, its tracking events, GET /deliveries and POST
    /deliveries (another shipment is not found).

    Args:
        status (ListShipmentsStatus | Unset):
        status_in (list[ListShipmentsStatusInItem] | Unset):
        role (ListShipmentsRole | Unset):
        order_id (str | Unset):
        driver_assigned (bool | Unset):
        q (str | Unset):
        counterparty (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        updated_after (datetime.datetime | Unset):
        updated_before (datetime.datetime | Unset):
        sort (ListShipmentsSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ShipmentList
    """

    return sync_detailed(
        client=client,
        status=status,
        status_in=status_in,
        role=role,
        order_id=order_id,
        driver_assigned=driver_assigned,
        q=q,
        counterparty=counterparty,
        created_after=created_after,
        created_before=created_before,
        updated_after=updated_after,
        updated_before=updated_before,
        sort=sort,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListShipmentsStatus | Unset = UNSET,
    status_in: list[ListShipmentsStatusInItem] | Unset = UNSET,
    role: ListShipmentsRole | Unset = UNSET,
    order_id: str | Unset = UNSET,
    driver_assigned: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    counterparty: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    updated_after: datetime.datetime | Unset = UNSET,
    updated_before: datetime.datetime | Unset = UNSET,
    sort: ListShipmentsSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ShipmentList]:
    """Shipments you ship, carry or receive

     Filters combine (all must hold). Each shipment carries its shipper, carrier and consignee by name.
    Without `sort` the list is in ID order, oldest first, as before. A person whose only access to
    shipments is the driver role sees only the shipments assigned to them (POST /shipments/{id}/assign-
    driver); the same holds for GET /shipments/{id}, its tracking events, GET /deliveries and POST
    /deliveries (another shipment is not found).

    Args:
        status (ListShipmentsStatus | Unset):
        status_in (list[ListShipmentsStatusInItem] | Unset):
        role (ListShipmentsRole | Unset):
        order_id (str | Unset):
        driver_assigned (bool | Unset):
        q (str | Unset):
        counterparty (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        updated_after (datetime.datetime | Unset):
        updated_before (datetime.datetime | Unset):
        sort (ListShipmentsSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ShipmentList]
    """

    kwargs = _get_kwargs(
        status=status,
        status_in=status_in,
        role=role,
        order_id=order_id,
        driver_assigned=driver_assigned,
        q=q,
        counterparty=counterparty,
        created_after=created_after,
        created_before=created_before,
        updated_after=updated_after,
        updated_before=updated_before,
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
    status: ListShipmentsStatus | Unset = UNSET,
    status_in: list[ListShipmentsStatusInItem] | Unset = UNSET,
    role: ListShipmentsRole | Unset = UNSET,
    order_id: str | Unset = UNSET,
    driver_assigned: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    counterparty: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    updated_after: datetime.datetime | Unset = UNSET,
    updated_before: datetime.datetime | Unset = UNSET,
    sort: ListShipmentsSort | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ShipmentList | None:
    """Shipments you ship, carry or receive

     Filters combine (all must hold). Each shipment carries its shipper, carrier and consignee by name.
    Without `sort` the list is in ID order, oldest first, as before. A person whose only access to
    shipments is the driver role sees only the shipments assigned to them (POST /shipments/{id}/assign-
    driver); the same holds for GET /shipments/{id}, its tracking events, GET /deliveries and POST
    /deliveries (another shipment is not found).

    Args:
        status (ListShipmentsStatus | Unset):
        status_in (list[ListShipmentsStatusInItem] | Unset):
        role (ListShipmentsRole | Unset):
        order_id (str | Unset):
        driver_assigned (bool | Unset):
        q (str | Unset):
        counterparty (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        updated_after (datetime.datetime | Unset):
        updated_before (datetime.datetime | Unset):
        sort (ListShipmentsSort | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ShipmentList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            status_in=status_in,
            role=role,
            order_id=order_id,
            driver_assigned=driver_assigned,
            q=q,
            counterparty=counterparty,
            created_after=created_after,
            created_before=created_before,
            updated_after=updated_after,
            updated_before=updated_before,
            sort=sort,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
