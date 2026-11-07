# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.approval import Approval
from ...models.approval_create import ApprovalCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ApprovalCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/approvals",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Approval | None:
    if response.status_code == 201:
        response_201 = Approval.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Approval]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ApprovalCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Approval]:
    """Request an approval for a gateable action (emits approval.requested)

     You must hold the action's own scope (for example invoices:write for invoice.issue). The target is
    checked and pinned at its current version; for create and change actions, payload is the exact body
    the operation will receive. One open request per action and target. The request needs
    approvals_required distinct approvers: what the approval policy's rule asks for at the target's
    amount (amount bands), at least one. Timeouts: A3 72 hours (reminder at 24, escalation at 48), A4 4
    hours. An AI agent credential may propose an A3 action only if its ai_class_ceiling is a3 or above.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Approval]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: ApprovalCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Approval | None:
    """Request an approval for a gateable action (emits approval.requested)

     You must hold the action's own scope (for example invoices:write for invoice.issue). The target is
    checked and pinned at its current version; for create and change actions, payload is the exact body
    the operation will receive. One open request per action and target. The request needs
    approvals_required distinct approvers: what the approval policy's rule asks for at the target's
    amount (amount bands), at least one. Timeouts: A3 72 hours (reminder at 24, escalation at 48), A4 4
    hours. An AI agent credential may propose an A3 action only if its ai_class_ceiling is a3 or above.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Approval
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ApprovalCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Approval]:
    """Request an approval for a gateable action (emits approval.requested)

     You must hold the action's own scope (for example invoices:write for invoice.issue). The target is
    checked and pinned at its current version; for create and change actions, payload is the exact body
    the operation will receive. One open request per action and target. The request needs
    approvals_required distinct approvers: what the approval policy's rule asks for at the target's
    amount (amount bands), at least one. Timeouts: A3 72 hours (reminder at 24, escalation at 48), A4 4
    hours. An AI agent credential may propose an A3 action only if its ai_class_ceiling is a3 or above.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Approval]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ApprovalCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Approval | None:
    """Request an approval for a gateable action (emits approval.requested)

     You must hold the action's own scope (for example invoices:write for invoice.issue). The target is
    checked and pinned at its current version; for create and change actions, payload is the exact body
    the operation will receive. One open request per action and target. The request needs
    approvals_required distinct approvers: what the approval policy's rule asks for at the target's
    amount (amount bands), at least one. Timeouts: A3 72 hours (reminder at 24, escalation at 48), A4 4
    hours. An AI agent credential may propose an A3 action only if its ai_class_ceiling is a3 or above.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Approval
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
