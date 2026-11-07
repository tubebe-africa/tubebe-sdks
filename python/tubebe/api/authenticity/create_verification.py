# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.verification import Verification
from ...models.verification_create import VerificationCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: VerificationCreate,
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
        "url": "/verifications",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Verification | None:
    if response.status_code == 201:
        response_201 = Verification.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Verification]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: VerificationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Verification]:
    """Verify a serialised pack at receipt, inspection or dispensing (Valid, Invalid or Pending; may emit
    verification.suspicious)

     The PPB response (result) with the Tubebe verdict and reason codes. A valid dispensing verification
    decommissions the pack as dispensed; any later verification of it is invalid: a notice (already
    dispensed) when it is only checked, suspicious when another organisation verifies it for dispensing
    or receiving. A pack decommissioned as destroyed or stolen is do_not_use. The brand owner is told of
    suspicious results and of scans of its destroyed or stolen packs. The verifier learns no pool, line
    or commissioned batch and expiry.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (VerificationCreate): Send the scanned code, or the GTIN and serial (with batch and
            expiry when the pack shows them), not both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Verification]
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
    body: VerificationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Verification | None:
    """Verify a serialised pack at receipt, inspection or dispensing (Valid, Invalid or Pending; may emit
    verification.suspicious)

     The PPB response (result) with the Tubebe verdict and reason codes. A valid dispensing verification
    decommissions the pack as dispensed; any later verification of it is invalid: a notice (already
    dispensed) when it is only checked, suspicious when another organisation verifies it for dispensing
    or receiving. A pack decommissioned as destroyed or stolen is do_not_use. The brand owner is told of
    suspicious results and of scans of its destroyed or stolen packs. The verifier learns no pool, line
    or commissioned batch and expiry.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (VerificationCreate): Send the scanned code, or the GTIN and serial (with batch and
            expiry when the pack shows them), not both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Verification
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
    body: VerificationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Verification]:
    """Verify a serialised pack at receipt, inspection or dispensing (Valid, Invalid or Pending; may emit
    verification.suspicious)

     The PPB response (result) with the Tubebe verdict and reason codes. A valid dispensing verification
    decommissions the pack as dispensed; any later verification of it is invalid: a notice (already
    dispensed) when it is only checked, suspicious when another organisation verifies it for dispensing
    or receiving. A pack decommissioned as destroyed or stolen is do_not_use. The brand owner is told of
    suspicious results and of scans of its destroyed or stolen packs. The verifier learns no pool, line
    or commissioned batch and expiry.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (VerificationCreate): Send the scanned code, or the GTIN and serial (with batch and
            expiry when the pack shows them), not both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Verification]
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
    body: VerificationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Verification | None:
    """Verify a serialised pack at receipt, inspection or dispensing (Valid, Invalid or Pending; may emit
    verification.suspicious)

     The PPB response (result) with the Tubebe verdict and reason codes. A valid dispensing verification
    decommissions the pack as dispensed; any later verification of it is invalid: a notice (already
    dispensed) when it is only checked, suspicious when another organisation verifies it for dispensing
    or receiving. A pack decommissioned as destroyed or stolen is do_not_use. The brand owner is told of
    suspicious results and of scans of its destroyed or stolen packs. The verifier learns no pool, line
    or commissioned batch and expiry.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (VerificationCreate): Send the scanned code, or the GTIN and serial (with batch and
            expiry when the pack shows them), not both.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Verification
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
