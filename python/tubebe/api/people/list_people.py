# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_people_status import ListPeopleStatus
from ...models.member_list import MemberList
from ...models.role import Role
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListPeopleStatus | Unset = "active",
    role: Role | Unset = UNSET,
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

    json_role: str | Unset = UNSET
    if not isinstance(role, Unset):
        json_role = role

    params["role"] = json_role

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/people",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> MemberList | None:
    if response.status_code == 200:
        response_200 = MemberList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[MemberList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListPeopleStatus | Unset = "active",
    role: Role | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[MemberList]:
    """The people of your organisation and their roles (administrators)

    Args:
        status (ListPeopleStatus | Unset):  Default: 'active'.
        role (Role | Unset): A role in the organisation (DS-215, DS-216; the set may be extended):
            admin (everything, plus people and settings; webhooks and usage are the administrator's
            only), orders (orders and the catalogue, and inventory), finance (invoices, payments,
            approvals; reads orders and shipments), dispatch (shipments and deliveries; reads orders,
            products and inventory), driver (deliveries: read them and record proof of delivery, for
            the shipments assigned to them; GET /people/drivers), viewer (read only). What a person
            may do is their roles within what the organisation's contract entitles.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemberList]
    """

    kwargs = _get_kwargs(
        status=status,
        role=role,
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
    status: ListPeopleStatus | Unset = "active",
    role: Role | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> MemberList | None:
    """The people of your organisation and their roles (administrators)

    Args:
        status (ListPeopleStatus | Unset):  Default: 'active'.
        role (Role | Unset): A role in the organisation (DS-215, DS-216; the set may be extended):
            admin (everything, plus people and settings; webhooks and usage are the administrator's
            only), orders (orders and the catalogue, and inventory), finance (invoices, payments,
            approvals; reads orders and shipments), dispatch (shipments and deliveries; reads orders,
            products and inventory), driver (deliveries: read them and record proof of delivery, for
            the shipments assigned to them; GET /people/drivers), viewer (read only). What a person
            may do is their roles within what the organisation's contract entitles.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemberList
    """

    return sync_detailed(
        client=client,
        status=status,
        role=role,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListPeopleStatus | Unset = "active",
    role: Role | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[MemberList]:
    """The people of your organisation and their roles (administrators)

    Args:
        status (ListPeopleStatus | Unset):  Default: 'active'.
        role (Role | Unset): A role in the organisation (DS-215, DS-216; the set may be extended):
            admin (everything, plus people and settings; webhooks and usage are the administrator's
            only), orders (orders and the catalogue, and inventory), finance (invoices, payments,
            approvals; reads orders and shipments), dispatch (shipments and deliveries; reads orders,
            products and inventory), driver (deliveries: read them and record proof of delivery, for
            the shipments assigned to them; GET /people/drivers), viewer (read only). What a person
            may do is their roles within what the organisation's contract entitles.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemberList]
    """

    kwargs = _get_kwargs(
        status=status,
        role=role,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListPeopleStatus | Unset = "active",
    role: Role | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> MemberList | None:
    """The people of your organisation and their roles (administrators)

    Args:
        status (ListPeopleStatus | Unset):  Default: 'active'.
        role (Role | Unset): A role in the organisation (DS-215, DS-216; the set may be extended):
            admin (everything, plus people and settings; webhooks and usage are the administrator's
            only), orders (orders and the catalogue, and inventory), finance (invoices, payments,
            approvals; reads orders and shipments), dispatch (shipments and deliveries; reads orders,
            products and inventory), driver (deliveries: read them and record proof of delivery, for
            the shipments assigned to them; GET /people/drivers), viewer (read only). What a person
            may do is their roles within what the organisation's contract entitles.
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemberList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            role=role,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
