# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.approval_policy import ApprovalPolicy
from ...models.approval_policy_update import ApprovalPolicyUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ApprovalPolicyUpdate,
    if_match: str | Unset = UNSET,
    tubebe_approval: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_approval, Unset):
        headers["Tubebe-Approval"] = tubebe_approval

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/approval-policy",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApprovalPolicy | None:
    if response.status_code == 200:
        response_200 = ApprovalPolicy.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApprovalPolicy]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ApprovalPolicyUpdate,
    if_match: str | Unset = UNSET,
    tubebe_approval: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ApprovalPolicy]:
    """Set which actions need an approval, the quorum and the amount bands (emits approval_policy.updated)

     Send required_actions (one approver at any amount) or rules (a quorum of up to 5 distinct approvers
    per action, and amount bands with a Money threshold per currency). A change that asks for the same
    or more everywhere applies at once. A change that asks for less anywhere (an action removed, a lower
    quorum, a higher or removed threshold, switching approvals off) loosens the control and needs an
    approval itself: request approval_policy.update with this body as payload, have it approved by as
    many approvals:decide principals (never the requester) as the strictest quorum the change lowers
    (one for a one-approver rule), then send this call with Tubebe-Approval. A looser policy never
    lowers the quorum of a request already made. Never available to an AI agent.

    Args:
        if_match (str | Unset):
        tubebe_approval (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalPolicyUpdate): Exactly one of required_actions (the short form) or rules.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalPolicy]
    """

    kwargs = _get_kwargs(
        body=body,
        if_match=if_match,
        tubebe_approval=tubebe_approval,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: ApprovalPolicyUpdate,
    if_match: str | Unset = UNSET,
    tubebe_approval: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ApprovalPolicy | None:
    """Set which actions need an approval, the quorum and the amount bands (emits approval_policy.updated)

     Send required_actions (one approver at any amount) or rules (a quorum of up to 5 distinct approvers
    per action, and amount bands with a Money threshold per currency). A change that asks for the same
    or more everywhere applies at once. A change that asks for less anywhere (an action removed, a lower
    quorum, a higher or removed threshold, switching approvals off) loosens the control and needs an
    approval itself: request approval_policy.update with this body as payload, have it approved by as
    many approvals:decide principals (never the requester) as the strictest quorum the change lowers
    (one for a one-approver rule), then send this call with Tubebe-Approval. A looser policy never
    lowers the quorum of a request already made. Never available to an AI agent.

    Args:
        if_match (str | Unset):
        tubebe_approval (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalPolicyUpdate): Exactly one of required_actions (the short form) or rules.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalPolicy
    """

    return sync_detailed(
        client=client,
        body=body,
        if_match=if_match,
        tubebe_approval=tubebe_approval,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ApprovalPolicyUpdate,
    if_match: str | Unset = UNSET,
    tubebe_approval: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ApprovalPolicy]:
    """Set which actions need an approval, the quorum and the amount bands (emits approval_policy.updated)

     Send required_actions (one approver at any amount) or rules (a quorum of up to 5 distinct approvers
    per action, and amount bands with a Money threshold per currency). A change that asks for the same
    or more everywhere applies at once. A change that asks for less anywhere (an action removed, a lower
    quorum, a higher or removed threshold, switching approvals off) loosens the control and needs an
    approval itself: request approval_policy.update with this body as payload, have it approved by as
    many approvals:decide principals (never the requester) as the strictest quorum the change lowers
    (one for a one-approver rule), then send this call with Tubebe-Approval. A looser policy never
    lowers the quorum of a request already made. Never available to an AI agent.

    Args:
        if_match (str | Unset):
        tubebe_approval (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalPolicyUpdate): Exactly one of required_actions (the short form) or rules.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalPolicy]
    """

    kwargs = _get_kwargs(
        body=body,
        if_match=if_match,
        tubebe_approval=tubebe_approval,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ApprovalPolicyUpdate,
    if_match: str | Unset = UNSET,
    tubebe_approval: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ApprovalPolicy | None:
    """Set which actions need an approval, the quorum and the amount bands (emits approval_policy.updated)

     Send required_actions (one approver at any amount) or rules (a quorum of up to 5 distinct approvers
    per action, and amount bands with a Money threshold per currency). A change that asks for the same
    or more everywhere applies at once. A change that asks for less anywhere (an action removed, a lower
    quorum, a higher or removed threshold, switching approvals off) loosens the control and needs an
    approval itself: request approval_policy.update with this body as payload, have it approved by as
    many approvals:decide principals (never the requester) as the strictest quorum the change lowers
    (one for a one-approver rule), then send this call with Tubebe-Approval. A looser policy never
    lowers the quorum of a request already made. Never available to an AI agent.

    Args:
        if_match (str | Unset):
        tubebe_approval (str | Unset):
        tubebe_version (str | Unset):
        body (ApprovalPolicyUpdate): Exactly one of required_actions (the short form) or rules.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalPolicy
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            if_match=if_match,
            tubebe_approval=tubebe_approval,
            tubebe_version=tubebe_version,
        )
    ).parsed
