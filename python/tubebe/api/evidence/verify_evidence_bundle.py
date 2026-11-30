# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.evidence_bundle import EvidenceBundle
from ...models.evidence_verification import EvidenceVerification
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: EvidenceBundle,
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
        "url": "/evidence/verifications",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EvidenceVerification | None:
    if response.status_code == 200:
        response_200 = EvidenceVerification.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EvidenceVerification]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: EvidenceBundle,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EvidenceVerification]:
    """Tubebe runs the offline verifier over a proof bundle

     Send a proof bundle in its JSON form (the CBOR form is accepted too, with Content-Type
    application/cbor). Tubebe runs the same checks as tubebe-verify with its own trust material and
    answers the state and every step. Nothing is stored and no record is read. A convenience only: an
    independent check uses tubebe-verify with the material of GET /evidence/trust, and does not rely on
    this answer.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (EvidenceBundle): A proof bundle (version 2), JSON form; GET
            /evidence/{evidence_id}/bundle with Accept application/cbor gives the CBOR form, which
            tubebe-verify also reads. It holds the per-evidence nonce: whoever has the bundle can link
            the record to the log, so share it only with whom you choose to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EvidenceVerification]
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
    body: EvidenceBundle,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EvidenceVerification | None:
    """Tubebe runs the offline verifier over a proof bundle

     Send a proof bundle in its JSON form (the CBOR form is accepted too, with Content-Type
    application/cbor). Tubebe runs the same checks as tubebe-verify with its own trust material and
    answers the state and every step. Nothing is stored and no record is read. A convenience only: an
    independent check uses tubebe-verify with the material of GET /evidence/trust, and does not rely on
    this answer.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (EvidenceBundle): A proof bundle (version 2), JSON form; GET
            /evidence/{evidence_id}/bundle with Accept application/cbor gives the CBOR form, which
            tubebe-verify also reads. It holds the per-evidence nonce: whoever has the bundle can link
            the record to the log, so share it only with whom you choose to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EvidenceVerification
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
    body: EvidenceBundle,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EvidenceVerification]:
    """Tubebe runs the offline verifier over a proof bundle

     Send a proof bundle in its JSON form (the CBOR form is accepted too, with Content-Type
    application/cbor). Tubebe runs the same checks as tubebe-verify with its own trust material and
    answers the state and every step. Nothing is stored and no record is read. A convenience only: an
    independent check uses tubebe-verify with the material of GET /evidence/trust, and does not rely on
    this answer.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (EvidenceBundle): A proof bundle (version 2), JSON form; GET
            /evidence/{evidence_id}/bundle with Accept application/cbor gives the CBOR form, which
            tubebe-verify also reads. It holds the per-evidence nonce: whoever has the bundle can link
            the record to the log, so share it only with whom you choose to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EvidenceVerification]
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
    body: EvidenceBundle,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EvidenceVerification | None:
    """Tubebe runs the offline verifier over a proof bundle

     Send a proof bundle in its JSON form (the CBOR form is accepted too, with Content-Type
    application/cbor). Tubebe runs the same checks as tubebe-verify with its own trust material and
    answers the state and every step. Nothing is stored and no record is read. A convenience only: an
    independent check uses tubebe-verify with the material of GET /evidence/trust, and does not rely on
    this answer.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (EvidenceBundle): A proof bundle (version 2), JSON form; GET
            /evidence/{evidence_id}/bundle with Accept application/cbor gives the CBOR form, which
            tubebe-verify also reads. It holds the per-evidence nonce: whoever has the bundle can link
            the record to the log, so share it only with whom you choose to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EvidenceVerification
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
