# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.approval_action import ApprovalAction
from ...models.approval_list import ApprovalList
from ...models.list_approvals_status import (
    ListApprovalsStatus,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListApprovalsStatus | Unset = UNSET,
    action: ApprovalAction | Unset = UNSET,
    target_id: str | Unset = UNSET,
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

    json_action: str | Unset = UNSET
    if not isinstance(action, Unset):
        json_action = action

    params["action"] = json_action

    params["target_id"] = target_id

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/approvals",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApprovalList | None:
    if response.status_code == 200:
        response_200 = ApprovalList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApprovalList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListApprovalsStatus | Unset = UNSET,
    action: ApprovalAction | Unset = UNSET,
    target_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ApprovalList]:
    """Approval requests of your organisation (the Approvals inbox)

    Args:
        status (ListApprovalsStatus | Unset):
        action (ApprovalAction | Unset): A gateable action: invoice.issue (POST
            /invoices/{id}/issue), trading_terms.create (POST /trading-terms), trading_terms.update
            (PATCH /trading-terms/{id}), trading_terms.end (POST /trading-terms/{id}/end),
            webhook_endpoint.create (POST /webhook-endpoints), webhook_endpoint.update (PATCH
            /webhook-endpoints/{id}), webhook_endpoint.delete (DELETE /webhook-endpoints/{id}),
            approval_policy.update (PATCH /approval-policy, when it loosens the policy),
            payment.create (POST /payments), payment_instruction.create (POST
            /payments/{id}/instructions), payment.cash_declare (POST /payments/{id}/cash-
            declarations), payment.confirm_receipt (POST /payments/{id}/confirm-receipt),
            payment_destination.create (POST /payment-destinations), payment_destination.change (POST
            /payment-destinations/{id}/versions). payment.create, payment_instruction.create,
            payment.cash_declare and payment_destination.change always need one (Tubebe Rail, R2-B.1,
            ADR-RAIL-07). New actions may be added.
        target_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalList]
    """

    kwargs = _get_kwargs(
        status=status,
        action=action,
        target_id=target_id,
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
    status: ListApprovalsStatus | Unset = UNSET,
    action: ApprovalAction | Unset = UNSET,
    target_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ApprovalList | None:
    """Approval requests of your organisation (the Approvals inbox)

    Args:
        status (ListApprovalsStatus | Unset):
        action (ApprovalAction | Unset): A gateable action: invoice.issue (POST
            /invoices/{id}/issue), trading_terms.create (POST /trading-terms), trading_terms.update
            (PATCH /trading-terms/{id}), trading_terms.end (POST /trading-terms/{id}/end),
            webhook_endpoint.create (POST /webhook-endpoints), webhook_endpoint.update (PATCH
            /webhook-endpoints/{id}), webhook_endpoint.delete (DELETE /webhook-endpoints/{id}),
            approval_policy.update (PATCH /approval-policy, when it loosens the policy),
            payment.create (POST /payments), payment_instruction.create (POST
            /payments/{id}/instructions), payment.cash_declare (POST /payments/{id}/cash-
            declarations), payment.confirm_receipt (POST /payments/{id}/confirm-receipt),
            payment_destination.create (POST /payment-destinations), payment_destination.change (POST
            /payment-destinations/{id}/versions). payment.create, payment_instruction.create,
            payment.cash_declare and payment_destination.change always need one (Tubebe Rail, R2-B.1,
            ADR-RAIL-07). New actions may be added.
        target_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalList
    """

    return sync_detailed(
        client=client,
        status=status,
        action=action,
        target_id=target_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListApprovalsStatus | Unset = UNSET,
    action: ApprovalAction | Unset = UNSET,
    target_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ApprovalList]:
    """Approval requests of your organisation (the Approvals inbox)

    Args:
        status (ListApprovalsStatus | Unset):
        action (ApprovalAction | Unset): A gateable action: invoice.issue (POST
            /invoices/{id}/issue), trading_terms.create (POST /trading-terms), trading_terms.update
            (PATCH /trading-terms/{id}), trading_terms.end (POST /trading-terms/{id}/end),
            webhook_endpoint.create (POST /webhook-endpoints), webhook_endpoint.update (PATCH
            /webhook-endpoints/{id}), webhook_endpoint.delete (DELETE /webhook-endpoints/{id}),
            approval_policy.update (PATCH /approval-policy, when it loosens the policy),
            payment.create (POST /payments), payment_instruction.create (POST
            /payments/{id}/instructions), payment.cash_declare (POST /payments/{id}/cash-
            declarations), payment.confirm_receipt (POST /payments/{id}/confirm-receipt),
            payment_destination.create (POST /payment-destinations), payment_destination.change (POST
            /payment-destinations/{id}/versions). payment.create, payment_instruction.create,
            payment.cash_declare and payment_destination.change always need one (Tubebe Rail, R2-B.1,
            ADR-RAIL-07). New actions may be added.
        target_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalList]
    """

    kwargs = _get_kwargs(
        status=status,
        action=action,
        target_id=target_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListApprovalsStatus | Unset = UNSET,
    action: ApprovalAction | Unset = UNSET,
    target_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ApprovalList | None:
    """Approval requests of your organisation (the Approvals inbox)

    Args:
        status (ListApprovalsStatus | Unset):
        action (ApprovalAction | Unset): A gateable action: invoice.issue (POST
            /invoices/{id}/issue), trading_terms.create (POST /trading-terms), trading_terms.update
            (PATCH /trading-terms/{id}), trading_terms.end (POST /trading-terms/{id}/end),
            webhook_endpoint.create (POST /webhook-endpoints), webhook_endpoint.update (PATCH
            /webhook-endpoints/{id}), webhook_endpoint.delete (DELETE /webhook-endpoints/{id}),
            approval_policy.update (PATCH /approval-policy, when it loosens the policy),
            payment.create (POST /payments), payment_instruction.create (POST
            /payments/{id}/instructions), payment.cash_declare (POST /payments/{id}/cash-
            declarations), payment.confirm_receipt (POST /payments/{id}/confirm-receipt),
            payment_destination.create (POST /payment-destinations), payment_destination.change (POST
            /payment-destinations/{id}/versions). payment.create, payment_instruction.create,
            payment.cash_declare and payment_destination.change always need one (Tubebe Rail, R2-B.1,
            ADR-RAIL-07). New actions may be added.
        target_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            action=action,
            target_id=target_id,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
