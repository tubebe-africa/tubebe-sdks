# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.import_mapping import ImportMapping
from ...models.import_mapping_create import ImportMappingCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ImportMappingCreate,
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
        "url": "/import-mappings",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ImportMapping | None:
    if response.status_code == 201:
        response_201 = ImportMapping.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ImportMapping]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ImportMappingCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ImportMapping]:
    """Save an import mapping (a new version of the name)

     Saves how the columns of your file map to the template's fields, under a name. Saving a name again
    makes the next version; earlier versions stay, so what a file was read with can always be told. A
    column mapped to `null` is ignored when the mapping is used. The Workspace saves a mapping only
    after a person has confirmed it on the screen; a mapping never sends anything by itself.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ImportMappingCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ImportMapping]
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
    body: ImportMappingCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ImportMapping | None:
    """Save an import mapping (a new version of the name)

     Saves how the columns of your file map to the template's fields, under a name. Saving a name again
    makes the next version; earlier versions stay, so what a file was read with can always be told. A
    column mapped to `null` is ignored when the mapping is used. The Workspace saves a mapping only
    after a person has confirmed it on the screen; a mapping never sends anything by itself.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ImportMappingCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ImportMapping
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
    body: ImportMappingCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ImportMapping]:
    """Save an import mapping (a new version of the name)

     Saves how the columns of your file map to the template's fields, under a name. Saving a name again
    makes the next version; earlier versions stay, so what a file was read with can always be told. A
    column mapped to `null` is ignored when the mapping is used. The Workspace saves a mapping only
    after a person has confirmed it on the screen; a mapping never sends anything by itself.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ImportMappingCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ImportMapping]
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
    body: ImportMappingCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ImportMapping | None:
    """Save an import mapping (a new version of the name)

     Saves how the columns of your file map to the template's fields, under a name. Saving a name again
    makes the next version; earlier versions stay, so what a file was read with can always be told. A
    column mapped to `null` is ignored when the mapping is used. The Workspace saves a mapping only
    after a person has confirmed it on the screen; a mapping never sends anything by itself.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ImportMappingCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ImportMapping
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
