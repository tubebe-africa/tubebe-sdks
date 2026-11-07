# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.consignment import Consignment
from ...models.consignment_input import ConsignmentInput
from ...types import UNSET, Response, Unset


def _get_kwargs(
    consignment_id: str,
    *,
    body: ConsignmentInput,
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
        "url": "/consignments/{consignment_id}".format(
            consignment_id=quote(str(consignment_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Consignment | None:
    if response.status_code == 200:
        response_200 = Consignment.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Consignment]:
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
    body: ConsignmentInput,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Consignment]:
    """Change a consignment (buyer, ports and mode only while a draft; emits consignment.updated)

    Args:
        consignment_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentInput): Create (number, buyer, destination_country, ports and mode
            required) or change; the buyer, ports and mode only while a draft.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Consignment]
    """

    kwargs = _get_kwargs(
        consignment_id=consignment_id,
        body=body,
        if_match=if_match,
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
    body: ConsignmentInput,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Consignment | None:
    """Change a consignment (buyer, ports and mode only while a draft; emits consignment.updated)

    Args:
        consignment_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentInput): Create (number, buyer, destination_country, ports and mode
            required) or change; the buyer, ports and mode only while a draft.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Consignment
    """

    return sync_detailed(
        consignment_id=consignment_id,
        client=client,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    consignment_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsignmentInput,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Consignment]:
    """Change a consignment (buyer, ports and mode only while a draft; emits consignment.updated)

    Args:
        consignment_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentInput): Create (number, buyer, destination_country, ports and mode
            required) or change; the buyer, ports and mode only while a draft.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Consignment]
    """

    kwargs = _get_kwargs(
        consignment_id=consignment_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    consignment_id: str,
    *,
    client: AuthenticatedClient,
    body: ConsignmentInput,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Consignment | None:
    """Change a consignment (buyer, ports and mode only while a draft; emits consignment.updated)

    Args:
        consignment_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (ConsignmentInput): Create (number, buyer, destination_country, ports and mode
            required) or change; the buyer, ports and mode only while a draft.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Consignment
    """

    return (
        await asyncio_detailed(
            consignment_id=consignment_id,
            client=client,
            body=body,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
