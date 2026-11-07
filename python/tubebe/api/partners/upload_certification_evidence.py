# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.certification_evidence import CertificationEvidence
from ...models.evidence_kind import EvidenceKind
from ...models.upload_certification_evidence_json_body import (
    UploadCertificationEvidenceJsonBody,
)
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    *,
    body: UploadCertificationEvidenceJsonBody | File | Unset = UNSET,
    kind: EvidenceKind,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_kind: str = kind
    params["kind"] = json_kind

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/partner/certification-evidence",
        "params": params,
    }

    if isinstance(body, UploadCertificationEvidenceJsonBody):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, File):
        _kwargs["content"] = body.payload
        headers["Content-Type"] = "application/pdf"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CertificationEvidence | None:
    if response.status_code == 202:
        response_202 = CertificationEvidence.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CertificationEvidence]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: UploadCertificationEvidenceJsonBody | File | Unset = UNSET,
    kind: EvidenceKind,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CertificationEvidence]:
    """Upload certification evidence (PDF or JSON, at most 20 MiB): quarantined until its malware scan

     A harness report, an SBOM (SPDX or CycloneDX JSON), a penetration test report (PDF) or a
    questionnaire export. The type is read from the bytes, never trusted from the header. Refused at
    once: other types (415), a PDF that declares active content (422 active_content), a file holding
    personal data (422 personal_data_found: certification evidence holds none, CC-18 and CC-20), more
    than 20 files waiting for a scan (429 evidence_scan_backlog). Answers 202 with the file quarantined:
    it is malware-scanned before anyone may read it, then clean, rejected (a finding; its content is
    destroyed) or scan_failed (no verdict after three attempts: never accepted unscanned; upload it
    again). Administrators signed in as a person only (403 person_required); an active partner profile
    (403 profile_not_active). 503 not_configured until the scanner and the buckets are set up in this
    environment. While partner_certification_enabled is off for your organisation this operation answers
    404 exactly as an unknown path.

    Args:
        kind (EvidenceKind):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (UploadCertificationEvidenceJsonBody): A harness report, SBOM or questionnaire export
            as JSON.
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CertificationEvidence]
    """

    kwargs = _get_kwargs(
        body=body,
        kind=kind,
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
    body: UploadCertificationEvidenceJsonBody | File | Unset = UNSET,
    kind: EvidenceKind,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CertificationEvidence | None:
    """Upload certification evidence (PDF or JSON, at most 20 MiB): quarantined until its malware scan

     A harness report, an SBOM (SPDX or CycloneDX JSON), a penetration test report (PDF) or a
    questionnaire export. The type is read from the bytes, never trusted from the header. Refused at
    once: other types (415), a PDF that declares active content (422 active_content), a file holding
    personal data (422 personal_data_found: certification evidence holds none, CC-18 and CC-20), more
    than 20 files waiting for a scan (429 evidence_scan_backlog). Answers 202 with the file quarantined:
    it is malware-scanned before anyone may read it, then clean, rejected (a finding; its content is
    destroyed) or scan_failed (no verdict after three attempts: never accepted unscanned; upload it
    again). Administrators signed in as a person only (403 person_required); an active partner profile
    (403 profile_not_active). 503 not_configured until the scanner and the buckets are set up in this
    environment. While partner_certification_enabled is off for your organisation this operation answers
    404 exactly as an unknown path.

    Args:
        kind (EvidenceKind):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (UploadCertificationEvidenceJsonBody): A harness report, SBOM or questionnaire export
            as JSON.
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CertificationEvidence
    """

    return sync_detailed(
        client=client,
        body=body,
        kind=kind,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: UploadCertificationEvidenceJsonBody | File | Unset = UNSET,
    kind: EvidenceKind,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[CertificationEvidence]:
    """Upload certification evidence (PDF or JSON, at most 20 MiB): quarantined until its malware scan

     A harness report, an SBOM (SPDX or CycloneDX JSON), a penetration test report (PDF) or a
    questionnaire export. The type is read from the bytes, never trusted from the header. Refused at
    once: other types (415), a PDF that declares active content (422 active_content), a file holding
    personal data (422 personal_data_found: certification evidence holds none, CC-18 and CC-20), more
    than 20 files waiting for a scan (429 evidence_scan_backlog). Answers 202 with the file quarantined:
    it is malware-scanned before anyone may read it, then clean, rejected (a finding; its content is
    destroyed) or scan_failed (no verdict after three attempts: never accepted unscanned; upload it
    again). Administrators signed in as a person only (403 person_required); an active partner profile
    (403 profile_not_active). 503 not_configured until the scanner and the buckets are set up in this
    environment. While partner_certification_enabled is off for your organisation this operation answers
    404 exactly as an unknown path.

    Args:
        kind (EvidenceKind):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (UploadCertificationEvidenceJsonBody): A harness report, SBOM or questionnaire export
            as JSON.
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CertificationEvidence]
    """

    kwargs = _get_kwargs(
        body=body,
        kind=kind,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: UploadCertificationEvidenceJsonBody | File | Unset = UNSET,
    kind: EvidenceKind,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> CertificationEvidence | None:
    """Upload certification evidence (PDF or JSON, at most 20 MiB): quarantined until its malware scan

     A harness report, an SBOM (SPDX or CycloneDX JSON), a penetration test report (PDF) or a
    questionnaire export. The type is read from the bytes, never trusted from the header. Refused at
    once: other types (415), a PDF that declares active content (422 active_content), a file holding
    personal data (422 personal_data_found: certification evidence holds none, CC-18 and CC-20), more
    than 20 files waiting for a scan (429 evidence_scan_backlog). Answers 202 with the file quarantined:
    it is malware-scanned before anyone may read it, then clean, rejected (a finding; its content is
    destroyed) or scan_failed (no verdict after three attempts: never accepted unscanned; upload it
    again). Administrators signed in as a person only (403 person_required); an active partner profile
    (403 profile_not_active). 503 not_configured until the scanner and the buckets are set up in this
    environment. While partner_certification_enabled is off for your organisation this operation answers
    404 exactly as an unknown path.

    Args:
        kind (EvidenceKind):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (UploadCertificationEvidenceJsonBody): A harness report, SBOM or questionnaire export
            as JSON.
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CertificationEvidence
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            kind=kind,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
