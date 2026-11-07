# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.commissioning import Commissioning
from ...models.commissioning_create import CommissioningCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CommissioningCreate,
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
        "url": "/commissionings",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Commissioning | None:
    if response.status_code == 200:
        response_200 = Commissioning.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = Commissioning.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Commissioning]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CommissioningCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Commissioning]:
    """Commission serials of a pool with batch and expiry at the line (emits commissioning.recorded)

     Up to 1,000 serials. Each is commissioned or listed in rejected with the reason. A resend with the
    same operation_id and content returns the original (200); the same operation_id with other content
    is 409 operation_id_reused. A closed pool is 409 invalid_state.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CommissioningCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Commissioning]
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
    body: CommissioningCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Commissioning | None:
    """Commission serials of a pool with batch and expiry at the line (emits commissioning.recorded)

     Up to 1,000 serials. Each is commissioned or listed in rejected with the reason. A resend with the
    same operation_id and content returns the original (200); the same operation_id with other content
    is 409 operation_id_reused. A closed pool is 409 invalid_state.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CommissioningCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Commissioning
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
    body: CommissioningCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Commissioning]:
    """Commission serials of a pool with batch and expiry at the line (emits commissioning.recorded)

     Up to 1,000 serials. Each is commissioned or listed in rejected with the reason. A resend with the
    same operation_id and content returns the original (200); the same operation_id with other content
    is 409 operation_id_reused. A closed pool is 409 invalid_state.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CommissioningCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Commissioning]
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
    body: CommissioningCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Commissioning | None:
    """Commission serials of a pool with batch and expiry at the line (emits commissioning.recorded)

     Up to 1,000 serials. Each is commissioned or listed in rejected with the reason. A resend with the
    same operation_id and content returns the original (200); the same operation_id with other content
    is 409 operation_id_reused. A closed pool is 409 invalid_state.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (CommissioningCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Commissioning
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
