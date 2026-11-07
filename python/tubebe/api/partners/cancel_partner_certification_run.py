# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.certification_run import CertificationRun
from ...types import UNSET, Response, Unset


def _get_kwargs(
    run_id: str,
    *,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/partner/certification-runs/{run_id}/cancel".format(
            run_id=quote(str(run_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CertificationRun | None:
    if response.status_code == 200:
        response_200 = CertificationRun.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CertificationRun]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CertificationRun]:
    """Cancel a queued run

     If-Match with the run's ETag (428 without it, 412 when stale). People only. While
    partner_certification_enabled is off for your organisation this operation answers 404 exactly as an
    unknown path.

    Args:
        run_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CertificationRun]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        if_match=if_match,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    run_id: str,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CertificationRun | None:
    """Cancel a queued run

     If-Match with the run's ETag (428 without it, 412 when stale). People only. While
    partner_certification_enabled is off for your organisation this operation answers 404 exactly as an
    unknown path.

    Args:
        run_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CertificationRun
    """

    return sync_detailed(
        run_id=run_id,
        client=client,
        if_match=if_match,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    run_id: str,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CertificationRun]:
    """Cancel a queued run

     If-Match with the run's ETag (428 without it, 412 when stale). People only. While
    partner_certification_enabled is off for your organisation this operation answers 404 exactly as an
    unknown path.

    Args:
        run_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CertificationRun]
    """

    kwargs = _get_kwargs(
        run_id=run_id,
        if_match=if_match,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    run_id: str,
    *,
    client: AuthenticatedClient,
    if_match: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CertificationRun | None:
    """Cancel a queued run

     If-Match with the run's ETag (428 without it, 412 when stale). People only. While
    partner_certification_enabled is off for your organisation this operation answers 404 exactly as an
    unknown path.

    Args:
        run_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CertificationRun
    """

    return (
        await asyncio_detailed(
            run_id=run_id,
            client=client,
            if_match=if_match,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
