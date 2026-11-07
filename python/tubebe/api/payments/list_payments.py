# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_payments_role import ListPaymentsRole
from ...models.payment_list import PaymentList
from ...models.payment_status import PaymentStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: PaymentStatus | Unset = UNSET,
    role: ListPaymentsRole | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    invoice_id: str | Unset = UNSET,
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

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_role: str | Unset = UNSET
    if not isinstance(role, Unset):
        json_role = role

    params["role"] = json_role

    params["trade_id"] = trade_id

    params["invoice_id"] = invoice_id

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
        "url": "/payments",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PaymentList | None:
    if response.status_code == 200:
        response_200 = PaymentList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PaymentList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: PaymentStatus | Unset = UNSET,
    role: ListPaymentsRole | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    invoice_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentList]:
    """Payments you make (buyer) or receive (supplier)

     Errors: 403 mode_disabled while payments_core_enabled is off (production: off). 422
    validation_failed.

    Args:
        status (PaymentStatus | Unset): ADR-RAIL-01 section 3. Paid from recheck_verified (an
            independent re-query agrees); settled = matched on a bank or provider statement;
            pending_review (timeout, outage, unknown result, conflicting evidence, late money) is
            never paid. disputed, refunded and reversed arrive with W1-2b. Clients must tolerate new
            values.
        role (ListPaymentsRole | Unset):
        trade_id (str | Unset):
        invoice_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentList]
    """

    kwargs = _get_kwargs(
        status=status,
        role=role,
        trade_id=trade_id,
        invoice_id=invoice_id,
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
    status: PaymentStatus | Unset = UNSET,
    role: ListPaymentsRole | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    invoice_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentList | None:
    """Payments you make (buyer) or receive (supplier)

     Errors: 403 mode_disabled while payments_core_enabled is off (production: off). 422
    validation_failed.

    Args:
        status (PaymentStatus | Unset): ADR-RAIL-01 section 3. Paid from recheck_verified (an
            independent re-query agrees); settled = matched on a bank or provider statement;
            pending_review (timeout, outage, unknown result, conflicting evidence, late money) is
            never paid. disputed, refunded and reversed arrive with W1-2b. Clients must tolerate new
            values.
        role (ListPaymentsRole | Unset):
        trade_id (str | Unset):
        invoice_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentList
    """

    return sync_detailed(
        client=client,
        status=status,
        role=role,
        trade_id=trade_id,
        invoice_id=invoice_id,
        created_after=created_after,
        created_before=created_before,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: PaymentStatus | Unset = UNSET,
    role: ListPaymentsRole | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    invoice_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentList]:
    """Payments you make (buyer) or receive (supplier)

     Errors: 403 mode_disabled while payments_core_enabled is off (production: off). 422
    validation_failed.

    Args:
        status (PaymentStatus | Unset): ADR-RAIL-01 section 3. Paid from recheck_verified (an
            independent re-query agrees); settled = matched on a bank or provider statement;
            pending_review (timeout, outage, unknown result, conflicting evidence, late money) is
            never paid. disputed, refunded and reversed arrive with W1-2b. Clients must tolerate new
            values.
        role (ListPaymentsRole | Unset):
        trade_id (str | Unset):
        invoice_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentList]
    """

    kwargs = _get_kwargs(
        status=status,
        role=role,
        trade_id=trade_id,
        invoice_id=invoice_id,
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
    status: PaymentStatus | Unset = UNSET,
    role: ListPaymentsRole | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    invoice_id: str | Unset = UNSET,
    created_after: datetime.datetime | Unset = UNSET,
    created_before: datetime.datetime | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentList | None:
    """Payments you make (buyer) or receive (supplier)

     Errors: 403 mode_disabled while payments_core_enabled is off (production: off). 422
    validation_failed.

    Args:
        status (PaymentStatus | Unset): ADR-RAIL-01 section 3. Paid from recheck_verified (an
            independent re-query agrees); settled = matched on a bank or provider statement;
            pending_review (timeout, outage, unknown result, conflicting evidence, late money) is
            never paid. disputed, refunded and reversed arrive with W1-2b. Clients must tolerate new
            values.
        role (ListPaymentsRole | Unset):
        trade_id (str | Unset):
        invoice_id (str | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            role=role,
            trade_id=trade_id,
            invoice_id=invoice_id,
            created_after=created_after,
            created_before=created_before,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
