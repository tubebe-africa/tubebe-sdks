# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.consignment_share_create import ConsignmentShareCreate
from ...models.consignment_share_created import ConsignmentShareCreated
from ...types import UNSET, Response, Unset


def _get_kwargs(
    consignment_id: str,
    *,
    body: ConsignmentShareCreate,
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
        "url": "/consignments/{consignment_id}/shares".format(
            consignment_id=quote(str(consignment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConsignmentShareCreated | None:
    if response.status_code == 201:
        response_201 = ConsignmentShareCreated.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConsignmentShareCreated]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    consignment_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsignmentShareCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConsignmentShareCreated]:
    """Give a buyer shared access to this consignment (registered buyer or link; people with step-up; emits
    consignment_share.granted)

    Args:
        consignment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentShareCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsignmentShareCreated]
    """

    kwargs = _get_kwargs(
        consignment_id=consignment_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    consignment_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsignmentShareCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConsignmentShareCreated | None:
    """Give a buyer shared access to this consignment (registered buyer or link; people with step-up; emits
    consignment_share.granted)

    Args:
        consignment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentShareCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsignmentShareCreated
    """

    return sync_detailed(
        consignment_id=consignment_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    consignment_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsignmentShareCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConsignmentShareCreated]:
    """Give a buyer shared access to this consignment (registered buyer or link; people with step-up; emits
    consignment_share.granted)

    Args:
        consignment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentShareCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsignmentShareCreated]
    """

    kwargs = _get_kwargs(
        consignment_id=consignment_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    consignment_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsignmentShareCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ConsignmentShareCreated | None:
    """Give a buyer shared access to this consignment (registered buyer or link; people with step-up; emits
    consignment_share.granted)

    Args:
        consignment_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentShareCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsignmentShareCreated
    """

    return (
        await asyncio_detailed(
            consignment_id=consignment_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
