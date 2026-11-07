# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.consent_grant import ConsentGrant
from ...models.consent_grant_create import ConsentGrantCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ConsentGrantCreate,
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
        "url": "/consent/grants",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConsentGrant | None:
    if response.status_code == 201:
        response_201 = ConsentGrant.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: ConsentGrantCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConsentGrant]:
    """Share trades with a registered recipient (people only, step-up; emits consent.granted)

     Admin: any grant. Finance: a grant of exactly one trade (CA-7). A person signed in to Tubebe ID with
    a step-up authentication (403 step_up_required); never a machine client (403 person_required) or an
    AI agent. The purpose must be one the recipient may receive and the packages ones the purpose allows
    (the database refuses any other). Every grant ends: by default 90 days from now, at most 12 months
    (CA-6). The grantor, the grantee and the counterparty of each covered trade are told
    (consent.granted).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsentGrantCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsentGrant]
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
    body: ConsentGrantCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConsentGrant | None:
    """Share trades with a registered recipient (people only, step-up; emits consent.granted)

     Admin: any grant. Finance: a grant of exactly one trade (CA-7). A person signed in to Tubebe ID with
    a step-up authentication (403 step_up_required); never a machine client (403 person_required) or an
    AI agent. The purpose must be one the recipient may receive and the packages ones the purpose allows
    (the database refuses any other). Every grant ends: by default 90 days from now, at most 12 months
    (CA-6). The grantor, the grantee and the counterparty of each covered trade are told
    (consent.granted).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsentGrantCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsentGrant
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
    body: ConsentGrantCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConsentGrant]:
    """Share trades with a registered recipient (people only, step-up; emits consent.granted)

     Admin: any grant. Finance: a grant of exactly one trade (CA-7). A person signed in to Tubebe ID with
    a step-up authentication (403 step_up_required); never a machine client (403 person_required) or an
    AI agent. The purpose must be one the recipient may receive and the packages ones the purpose allows
    (the database refuses any other). Every grant ends: by default 90 days from now, at most 12 months
    (CA-6). The grantor, the grantee and the counterparty of each covered trade are told
    (consent.granted).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsentGrantCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsentGrant]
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
    body: ConsentGrantCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConsentGrant | None:
    """Share trades with a registered recipient (people only, step-up; emits consent.granted)

     Admin: any grant. Finance: a grant of exactly one trade (CA-7). A person signed in to Tubebe ID with
    a step-up authentication (403 step_up_required); never a machine client (403 person_required) or an
    AI agent. The purpose must be one the recipient may receive and the packages ones the purpose allows
    (the database refuses any other). Every grant ends: by default 90 days from now, at most 12 months
    (CA-6). The grantor, the grantee and the counterparty of each covered trade are told
    (consent.granted).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsentGrantCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsentGrant
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
