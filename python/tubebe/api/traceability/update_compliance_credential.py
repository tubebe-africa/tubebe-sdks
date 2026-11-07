# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.compliance_credential import ComplianceCredential
from ...models.compliance_credential_update import ComplianceCredentialUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    credential_id: str,
    *,
    body: ComplianceCredentialUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/compliance-credentials/{credential_id}".format(
            credential_id=quote(str(credential_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ComplianceCredential | None:
    if response.status_code == 200:
        response_200 = ComplianceCredential.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ComplianceCredential]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credential_id: str,
    *,
    client: AuthenticatedClient,
    body: ComplianceCredentialUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ComplianceCredential]:
    """Renew a credential: a new expiry, issuer or evidence (emits compliance_credential.updated)

    Args:
        credential_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ComplianceCredentialUpdate): A renewal. The kind and number are the credential's
            identity and never change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ComplianceCredential]
    """

    kwargs = _get_kwargs(
        credential_id=credential_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credential_id: str,
    *,
    client: AuthenticatedClient,
    body: ComplianceCredentialUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ComplianceCredential | None:
    """Renew a credential: a new expiry, issuer or evidence (emits compliance_credential.updated)

    Args:
        credential_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ComplianceCredentialUpdate): A renewal. The kind and number are the credential's
            identity and never change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ComplianceCredential
    """

    return sync_detailed(
        credential_id=credential_id,
        client=client,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    credential_id: str,
    *,
    client: AuthenticatedClient,
    body: ComplianceCredentialUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ComplianceCredential]:
    """Renew a credential: a new expiry, issuer or evidence (emits compliance_credential.updated)

    Args:
        credential_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ComplianceCredentialUpdate): A renewal. The kind and number are the credential's
            identity and never change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ComplianceCredential]
    """

    kwargs = _get_kwargs(
        credential_id=credential_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credential_id: str,
    *,
    client: AuthenticatedClient,
    body: ComplianceCredentialUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ComplianceCredential | None:
    """Renew a credential: a new expiry, issuer or evidence (emits compliance_credential.updated)

    Args:
        credential_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ComplianceCredentialUpdate): A renewal. The kind and number are the credential's
            identity and never change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ComplianceCredential
    """

    return (
        await asyncio_detailed(
            credential_id=credential_id,
            client=client,
            body=body,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
