# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recall import Recall
from ...models.recall_withdraw import RecallWithdraw
from ...types import UNSET, Response, Unset


def _get_kwargs(
    recall_id: str,
    *,
    body: RecallWithdraw | Unset = UNSET,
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
        "url": "/recalls/{recall_id}/withdraw".format(
            recall_id=quote(str(recall_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Recall | None:
    if response.status_code == 200:
        response_200 = Recall.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Recall]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    recall_id: str,
    *,
    client: AuthenticatedClient,
    body: RecallWithdraw | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Recall]:
    """Withdraw a recall issued in error (emits recall.withdrawn)

     Only the brand owner that issued it. Its batches verify, ship and move normally again; the
    participants it reached are told. Unlike issuing, withdrawing is refused while your account is
    suspended or terminated (403 account_suspended or account_terminated): it puts batches back into
    circulation.

    Args:
        recall_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (RecallWithdraw | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Recall]
    """

    kwargs = _get_kwargs(
        recall_id=recall_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    recall_id: str,
    *,
    client: AuthenticatedClient,
    body: RecallWithdraw | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Recall | None:
    """Withdraw a recall issued in error (emits recall.withdrawn)

     Only the brand owner that issued it. Its batches verify, ship and move normally again; the
    participants it reached are told. Unlike issuing, withdrawing is refused while your account is
    suspended or terminated (403 account_suspended or account_terminated): it puts batches back into
    circulation.

    Args:
        recall_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (RecallWithdraw | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Recall
    """

    return sync_detailed(
        recall_id=recall_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    recall_id: str,
    *,
    client: AuthenticatedClient,
    body: RecallWithdraw | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Recall]:
    """Withdraw a recall issued in error (emits recall.withdrawn)

     Only the brand owner that issued it. Its batches verify, ship and move normally again; the
    participants it reached are told. Unlike issuing, withdrawing is refused while your account is
    suspended or terminated (403 account_suspended or account_terminated): it puts batches back into
    circulation.

    Args:
        recall_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (RecallWithdraw | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Recall]
    """

    kwargs = _get_kwargs(
        recall_id=recall_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    recall_id: str,
    *,
    client: AuthenticatedClient,
    body: RecallWithdraw | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Recall | None:
    """Withdraw a recall issued in error (emits recall.withdrawn)

     Only the brand owner that issued it. Its batches verify, ship and move normally again; the
    participants it reached are told. Unlike issuing, withdrawing is refused while your account is
    suspended or terminated (403 account_suspended or account_terminated): it puts batches back into
    circulation.

    Args:
        recall_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (RecallWithdraw | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Recall
    """

    return (
        await asyncio_detailed(
            recall_id=recall_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
