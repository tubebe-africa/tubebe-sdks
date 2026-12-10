# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.batch_problem_report import BatchProblemReport
from ...models.batch_problem_report_dismiss import BatchProblemReportDismiss
from ...types import UNSET, Response, Unset


def _get_kwargs(
    report_id: str,
    *,
    body: BatchProblemReportDismiss,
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
        "url": "/batch-problem-reports/{report_id}/dismiss".format(
            report_id=quote(str(report_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BatchProblemReport | None:
    if response.status_code == 200:
        response_200 = BatchProblemReport.from_dict(response.json())

        return response_200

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
    report_id: str,
    *,
    client: AuthenticatedClient,
    body: BatchProblemReportDismiss,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[BatchProblemReport]:
    """Answer a batch problem report without a recall

     The brand owner only (403 not_permitted for the reporter), an open report only (409 invalid_state).
    A person signed in to the Workspace (403 person_required). To recall instead, issue the recall with
    problem_report_id.

    Args:
        report_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (BatchProblemReportDismiss):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchProblemReport]
    """

    kwargs = _get_kwargs(
        report_id=report_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    report_id: str,
    *,
    client: AuthenticatedClient,
    body: BatchProblemReportDismiss,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> BatchProblemReport | None:
    """Answer a batch problem report without a recall

     The brand owner only (403 not_permitted for the reporter), an open report only (409 invalid_state).
    A person signed in to the Workspace (403 person_required). To recall instead, issue the recall with
    problem_report_id.

    Args:
        report_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (BatchProblemReportDismiss):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchProblemReport
    """

    return sync_detailed(
        report_id=report_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    report_id: str,
    *,
    client: AuthenticatedClient,
    body: BatchProblemReportDismiss,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[BatchProblemReport]:
    """Answer a batch problem report without a recall

     The brand owner only (403 not_permitted for the reporter), an open report only (409 invalid_state).
    A person signed in to the Workspace (403 person_required). To recall instead, issue the recall with
    problem_report_id.

    Args:
        report_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (BatchProblemReportDismiss):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchProblemReport]
    """

    kwargs = _get_kwargs(
        report_id=report_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    report_id: str,
    *,
    client: AuthenticatedClient,
    body: BatchProblemReportDismiss,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> BatchProblemReport | None:
    """Answer a batch problem report without a recall

     The brand owner only (403 not_permitted for the reporter), an open report only (409 invalid_state).
    A person signed in to the Workspace (403 person_required). To recall instead, issue the recall with
    problem_report_id.

    Args:
        report_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (BatchProblemReportDismiss):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchProblemReport
    """

    return (
        await asyncio_detailed(
            report_id=report_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
