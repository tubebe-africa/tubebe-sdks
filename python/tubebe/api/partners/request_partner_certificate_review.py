# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.certificate import Certificate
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
        "url": "/partner/certification-runs/{run_id}/certificate-review".format(
            run_id=quote(str(run_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Certificate | None:
    if response.status_code == 201:
        response_201 = Certificate.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Certificate]:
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
) -> Response[Certificate]:
    """Ask Tubebe to review a passed run (DS-111: within 14 days)

     A run that passes now enters Tubebe's review queue by itself (its status becomes consumed and the
    certificate appears under GET /v1/partner/certificates in pending_review), so this request is needed
    only when it did not: for example when the revision had another certificate under review or in force
    at the time. Only a passed run whose report is still valid (14 days, DS-111: 409 report_expired
    after that; run again) of a revision whose content is still the run's; a run already queued answers
    409. Tubebe reviews within 5 business days (an internal target) and issues or rejects the
    certificate with two people (emits partner_certificate.review_requested). If-Match with the run's
    ETag. People only. While partner_certification_enabled is off for your organisation this operation
    answers 404 exactly as an unknown path.

    Args:
        run_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Certificate]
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
) -> Certificate | None:
    """Ask Tubebe to review a passed run (DS-111: within 14 days)

     A run that passes now enters Tubebe's review queue by itself (its status becomes consumed and the
    certificate appears under GET /v1/partner/certificates in pending_review), so this request is needed
    only when it did not: for example when the revision had another certificate under review or in force
    at the time. Only a passed run whose report is still valid (14 days, DS-111: 409 report_expired
    after that; run again) of a revision whose content is still the run's; a run already queued answers
    409. Tubebe reviews within 5 business days (an internal target) and issues or rejects the
    certificate with two people (emits partner_certificate.review_requested). If-Match with the run's
    ETag. People only. While partner_certification_enabled is off for your organisation this operation
    answers 404 exactly as an unknown path.

    Args:
        run_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Certificate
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
) -> Response[Certificate]:
    """Ask Tubebe to review a passed run (DS-111: within 14 days)

     A run that passes now enters Tubebe's review queue by itself (its status becomes consumed and the
    certificate appears under GET /v1/partner/certificates in pending_review), so this request is needed
    only when it did not: for example when the revision had another certificate under review or in force
    at the time. Only a passed run whose report is still valid (14 days, DS-111: 409 report_expired
    after that; run again) of a revision whose content is still the run's; a run already queued answers
    409. Tubebe reviews within 5 business days (an internal target) and issues or rejects the
    certificate with two people (emits partner_certificate.review_requested). If-Match with the run's
    ETag. People only. While partner_certification_enabled is off for your organisation this operation
    answers 404 exactly as an unknown path.

    Args:
        run_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Certificate]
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
) -> Certificate | None:
    """Ask Tubebe to review a passed run (DS-111: within 14 days)

     A run that passes now enters Tubebe's review queue by itself (its status becomes consumed and the
    certificate appears under GET /v1/partner/certificates in pending_review), so this request is needed
    only when it did not: for example when the revision had another certificate under review or in force
    at the time. Only a passed run whose report is still valid (14 days, DS-111: 409 report_expired
    after that; run again) of a revision whose content is still the run's; a run already queued answers
    409. Tubebe reviews within 5 business days (an internal target) and issues or rejects the
    certificate with two people (emits partner_certificate.review_requested). If-Match with the run's
    ETag. People only. While partner_certification_enabled is off for your organisation this operation
    answers 404 exactly as an unknown path.

    Args:
        run_id (str):
        if_match (str | Unset):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Certificate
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
