# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.approval import Approval
from ...models.approval_reject import ApprovalReject
from ...types import UNSET, Response, Unset


def _get_kwargs(
    approval_id: str,
    *,
    body: ApprovalReject,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/approvals/{approval_id}/reject".format(
            approval_id=quote(str(approval_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Approval | None:
    if response.status_code == 200:
        response_200 = Approval.from_dict(response.json())

        return response_200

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
    approval_id: str,
    *,
    client: AuthenticatedClient,
    body: ApprovalReject,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Approval]:
    """Reject a pending request with a reason (emits approval.rejected)

     Needs approvals:decide and the action's own scope; never the requester, never an AI agent, never a
    principal that already decided on it. One rejection ends the request, whatever approvals it had.
    Nothing runs, and the identical request cannot be submitted again.

    Args:
        approval_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalReject):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Approval]
    """

    kwargs = _get_kwargs(
        approval_id=approval_id,
        body=body,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    approval_id: str,
    *,
    client: AuthenticatedClient,
    body: ApprovalReject,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Approval | None:
    """Reject a pending request with a reason (emits approval.rejected)

     Needs approvals:decide and the action's own scope; never the requester, never an AI agent, never a
    principal that already decided on it. One rejection ends the request, whatever approvals it had.
    Nothing runs, and the identical request cannot be submitted again.

    Args:
        approval_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalReject):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Approval
    """

    return sync_detailed(
        approval_id=approval_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    approval_id: str,
    *,
    client: AuthenticatedClient,
    body: ApprovalReject,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Approval]:
    """Reject a pending request with a reason (emits approval.rejected)

     Needs approvals:decide and the action's own scope; never the requester, never an AI agent, never a
    principal that already decided on it. One rejection ends the request, whatever approvals it had.
    Nothing runs, and the identical request cannot be submitted again.

    Args:
        approval_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalReject):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Approval]
    """

    kwargs = _get_kwargs(
        approval_id=approval_id,
        body=body,
        idempotency_key=idempotency_key,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    approval_id: str,
    *,
    client: AuthenticatedClient,
    body: ApprovalReject,
    idempotency_key: str | Unset = UNSET,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Approval | None:
    """Reject a pending request with a reason (emits approval.rejected)

     Needs approvals:decide and the action's own scope; never the requester, never an AI agent, never a
    principal that already decided on it. One rejection ends the request, whatever approvals it had.
    Nothing runs, and the identical request cannot be submitted again.

    Args:
        approval_id (str):
        idempotency_key (str | Unset):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalReject):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Approval
    """

    return (
        await asyncio_detailed(
            approval_id=approval_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
