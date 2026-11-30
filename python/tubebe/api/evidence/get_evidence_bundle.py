# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.evidence_bundle import EvidenceBundle
from ...types import UNSET, Response, Unset


def _get_kwargs(
    evidence_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/evidence/{evidence_id}/bundle".format(
            evidence_id=quote(str(evidence_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EvidenceBundle | None:
    if response.status_code == 200:
        response_200 = EvidenceBundle.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EvidenceBundle]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    evidence_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[EvidenceBundle]:
    """The proof bundle, for an independent verifier

     JSON by default; Accept application/cbor gives the CBOR form. The bundle holds the evidence's nonce,
    so each download is recorded. 409 until the evidence is in a log checkpoint; 410 when it was erased.

    Args:
        evidence_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EvidenceBundle]
    """

    kwargs = _get_kwargs(
        evidence_id=evidence_id,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    evidence_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> EvidenceBundle | None:
    """The proof bundle, for an independent verifier

     JSON by default; Accept application/cbor gives the CBOR form. The bundle holds the evidence's nonce,
    so each download is recorded. 409 until the evidence is in a log checkpoint; 410 when it was erased.

    Args:
        evidence_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EvidenceBundle
    """

    return sync_detailed(
        evidence_id=evidence_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    evidence_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[EvidenceBundle]:
    """The proof bundle, for an independent verifier

     JSON by default; Accept application/cbor gives the CBOR form. The bundle holds the evidence's nonce,
    so each download is recorded. 409 until the evidence is in a log checkpoint; 410 when it was erased.

    Args:
        evidence_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EvidenceBundle]
    """

    kwargs = _get_kwargs(
        evidence_id=evidence_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    evidence_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> EvidenceBundle | None:
    """The proof bundle, for an independent verifier

     JSON by default; Accept application/cbor gives the CBOR form. The bundle holds the evidence's nonce,
    so each download is recorded. 409 until the evidence is in a log checkpoint; 410 when it was erased.

    Args:
        evidence_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EvidenceBundle
    """

    return (
        await asyncio_detailed(
            evidence_id=evidence_id,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
