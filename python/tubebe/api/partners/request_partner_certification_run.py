# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.certification_run import CertificationRun
from ...models.certification_run_create import CertificationRunCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CertificationRunCreate,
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
        "url": "/partner/certification-runs",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CertificationRun | None:
    if response.status_code == 201:
        response_201 = CertificationRun.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: CertificationRunCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CertificationRun]:
    """Request a certification run of a listing revision

     The run is bound to the revision's content digest, its solution version (version_digest, required)
    and its declared scopes. The revision's content must be frozen (submitted, in screening or approved:
    409 invalid_transition otherwise); one queued run per revision. Evidence: your clean certification
    evidence files, at most 200 MiB. The results come from the certification harness or are recorded by
    Tubebe; you never record them. Administrators signed in as a person only (403 person_required); an
    active partner profile (403 profile_not_active). While partner_certification_enabled is off for your
    organisation this operation answers 404 exactly as an unknown path.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CertificationRunCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CertificationRun]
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
    body: CertificationRunCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CertificationRun | None:
    """Request a certification run of a listing revision

     The run is bound to the revision's content digest, its solution version (version_digest, required)
    and its declared scopes. The revision's content must be frozen (submitted, in screening or approved:
    409 invalid_transition otherwise); one queued run per revision. Evidence: your clean certification
    evidence files, at most 200 MiB. The results come from the certification harness or are recorded by
    Tubebe; you never record them. Administrators signed in as a person only (403 person_required); an
    active partner profile (403 profile_not_active). While partner_certification_enabled is off for your
    organisation this operation answers 404 exactly as an unknown path.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CertificationRunCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CertificationRun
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
    body: CertificationRunCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CertificationRun]:
    """Request a certification run of a listing revision

     The run is bound to the revision's content digest, its solution version (version_digest, required)
    and its declared scopes. The revision's content must be frozen (submitted, in screening or approved:
    409 invalid_transition otherwise); one queued run per revision. Evidence: your clean certification
    evidence files, at most 200 MiB. The results come from the certification harness or are recorded by
    Tubebe; you never record them. Administrators signed in as a person only (403 person_required); an
    active partner profile (403 profile_not_active). While partner_certification_enabled is off for your
    organisation this operation answers 404 exactly as an unknown path.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CertificationRunCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CertificationRun]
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
    body: CertificationRunCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CertificationRun | None:
    """Request a certification run of a listing revision

     The run is bound to the revision's content digest, its solution version (version_digest, required)
    and its declared scopes. The revision's content must be frozen (submitted, in screening or approved:
    409 invalid_transition otherwise); one queued run per revision. Evidence: your clean certification
    evidence files, at most 200 MiB. The results come from the certification harness or are recorded by
    Tubebe; you never record them. Administrators signed in as a person only (403 person_required); an
    active partner profile (403 profile_not_active). While partner_certification_enabled is off for your
    organisation this operation answers 404 exactly as an unknown path.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CertificationRunCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CertificationRun
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
