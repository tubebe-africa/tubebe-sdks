# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.certificate_record import CertificateRecord
from ...types import UNSET, Response, Unset


def _get_kwargs(
    certificate_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/directory/certificates/{certificate_id}".format(
            certificate_id=quote(str(certificate_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CertificateRecord | None:
    if response.status_code == 200:
        response_200 = CertificateRecord.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CertificateRecord]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    certificate_id: str,
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[CertificateRecord]:
    """The public verification record of a certificate

     An issued certificate's status (certified, suspended, revoked, expired), what it certifies, its
    validity and its signature. Suspension and revocation show at once (never cached: Cache-Control no-
    store). Under review, rejected and unknown certificates answer the same 404. No per-call audit row.
    The developer portal's "Check a certificate" page (/certificates/{certificate_id}) reads this record
    and verifies the signature in the browser. While certificate_verification_enabled is off this
    operation answers 404 exactly as an unknown path (text, not a problem), before any database call; it
    does not depend on partner_directory_public_enabled.

    Args:
        certificate_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CertificateRecord]
    """

    kwargs = _get_kwargs(
        certificate_id=certificate_id,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    certificate_id: str,
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> CertificateRecord | None:
    """The public verification record of a certificate

     An issued certificate's status (certified, suspended, revoked, expired), what it certifies, its
    validity and its signature. Suspension and revocation show at once (never cached: Cache-Control no-
    store). Under review, rejected and unknown certificates answer the same 404. No per-call audit row.
    The developer portal's "Check a certificate" page (/certificates/{certificate_id}) reads this record
    and verifies the signature in the browser. While certificate_verification_enabled is off this
    operation answers 404 exactly as an unknown path (text, not a problem), before any database call; it
    does not depend on partner_directory_public_enabled.

    Args:
        certificate_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CertificateRecord
    """

    return sync_detailed(
        certificate_id=certificate_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    certificate_id: str,
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[CertificateRecord]:
    """The public verification record of a certificate

     An issued certificate's status (certified, suspended, revoked, expired), what it certifies, its
    validity and its signature. Suspension and revocation show at once (never cached: Cache-Control no-
    store). Under review, rejected and unknown certificates answer the same 404. No per-call audit row.
    The developer portal's "Check a certificate" page (/certificates/{certificate_id}) reads this record
    and verifies the signature in the browser. While certificate_verification_enabled is off this
    operation answers 404 exactly as an unknown path (text, not a problem), before any database call; it
    does not depend on partner_directory_public_enabled.

    Args:
        certificate_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CertificateRecord]
    """

    kwargs = _get_kwargs(
        certificate_id=certificate_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    certificate_id: str,
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> CertificateRecord | None:
    """The public verification record of a certificate

     An issued certificate's status (certified, suspended, revoked, expired), what it certifies, its
    validity and its signature. Suspension and revocation show at once (never cached: Cache-Control no-
    store). Under review, rejected and unknown certificates answer the same 404. No per-call audit row.
    The developer portal's "Check a certificate" page (/certificates/{certificate_id}) reads this record
    and verifies the signature in the browser. While certificate_verification_enabled is off this
    operation answers 404 exactly as an unknown path (text, not a problem), before any database call; it
    does not depend on partner_directory_public_enabled.

    Args:
        certificate_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CertificateRecord
    """

    return (
        await asyncio_detailed(
            certificate_id=certificate_id,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
