# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.consent_grant import ConsentGrant
from ...models.consent_grant_revoke import ConsentGrantRevoke
from ...types import UNSET, Response, Unset


def _get_kwargs(
    grant_id: str,
    *,
    body: ConsentGrantRevoke | Unset = UNSET,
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
        "url": "/consent/grants/{grant_id}/revoke".format(
            grant_id=quote(str(grant_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConsentGrant | None:
    if response.status_code == 200:
        response_200 = ConsentGrant.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConsentGrant]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    grant_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsentGrantRevoke | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConsentGrant]:
    """Stop sharing at once (people only, step-up; emits consent.revoked)

     The recipient's next request is refused: every shared read checks the grant at the moment of the
    read. Admin any grant; Finance a single-trade grant. Allowed whatever the account's state (a safety
    action).

    Args:
        grant_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsentGrantRevoke | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsentGrant]
    """

    kwargs = _get_kwargs(
        grant_id=grant_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    grant_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsentGrantRevoke | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConsentGrant | None:
    """Stop sharing at once (people only, step-up; emits consent.revoked)

     The recipient's next request is refused: every shared read checks the grant at the moment of the
    read. Admin any grant; Finance a single-trade grant. Allowed whatever the account's state (a safety
    action).

    Args:
        grant_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsentGrantRevoke | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsentGrant
    """

    return sync_detailed(
        grant_id=grant_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    grant_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsentGrantRevoke | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConsentGrant]:
    """Stop sharing at once (people only, step-up; emits consent.revoked)

     The recipient's next request is refused: every shared read checks the grant at the moment of the
    read. Admin any grant; Finance a single-trade grant. Allowed whatever the account's state (a safety
    action).

    Args:
        grant_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsentGrantRevoke | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsentGrant]
    """

    kwargs = _get_kwargs(
        grant_id=grant_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    grant_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsentGrantRevoke | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConsentGrant | None:
    """Stop sharing at once (people only, step-up; emits consent.revoked)

     The recipient's next request is refused: every shared read checks the grant at the moment of the
    read. Admin any grant; Finance a single-trade grant. Allowed whatever the account's state (a safety
    action).

    Args:
        grant_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsentGrantRevoke | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsentGrant
    """

    return (
        await asyncio_detailed(
            grant_id=grant_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
