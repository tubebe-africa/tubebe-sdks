# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.batch_problem_report import BatchProblemReport
from ...models.batch_problem_report_create import BatchProblemReportCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BatchProblemReportCreate,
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
        "url": "/batch-problem-reports",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BatchProblemReport | None:
    if response.status_code == 201:
        response_201 = BatchProblemReport.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BatchProblemReport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BatchProblemReportCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[BatchProblemReport]:
    """Report a problem with a batch to its brand owner

     For a batch you handled (a stock movement, an order or despatch line, or a custody check of it), of
    a GTIN registered on Tubebe to another organisation; otherwise 404, which discloses nothing about
    the batch. The brand owner sees a critical Control Tower alert and recalls or dismisses. A person
    signed in to the Workspace (403 person_required).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (BatchProblemReportCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchProblemReport]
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
    body: BatchProblemReportCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> BatchProblemReport | None:
    """Report a problem with a batch to its brand owner

     For a batch you handled (a stock movement, an order or despatch line, or a custody check of it), of
    a GTIN registered on Tubebe to another organisation; otherwise 404, which discloses nothing about
    the batch. The brand owner sees a critical Control Tower alert and recalls or dismisses. A person
    signed in to the Workspace (403 person_required).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (BatchProblemReportCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchProblemReport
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
    body: BatchProblemReportCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[BatchProblemReport]:
    """Report a problem with a batch to its brand owner

     For a batch you handled (a stock movement, an order or despatch line, or a custody check of it), of
    a GTIN registered on Tubebe to another organisation; otherwise 404, which discloses nothing about
    the batch. The brand owner sees a critical Control Tower alert and recalls or dismisses. A person
    signed in to the Workspace (403 person_required).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (BatchProblemReportCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchProblemReport]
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
    body: BatchProblemReportCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> BatchProblemReport | None:
    """Report a problem with a batch to its brand owner

     For a batch you handled (a stock movement, an order or despatch line, or a custody check of it), of
    a GTIN registered on Tubebe to another organisation; otherwise 404, which discloses nothing about
    the batch. The brand owner sees a critical Control Tower alert and recalls or dismisses. A person
    signed in to the Workspace (403 person_required).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (BatchProblemReportCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchProblemReport
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
