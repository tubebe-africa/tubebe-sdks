# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.product_batch_result import ProductBatchResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    batch_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/products/batches/{batch_id}".format(
            batch_id=quote(str(batch_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProductBatchResult | None:
    if response.status_code == 200:
        response_200 = ProductBatchResult.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ProductBatchResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    batch_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[ProductBatchResult]:
    """The stored answer of a product batch you sent, by its batch_id

     What POST /products/batches answered for this batch_id (item by item), with `created_at`, when that
    run happened. Reads only; nothing is applied. 404 when your organisation never sent a batch with
    this batch_id; 409 request_in_progress while its first run has not committed.

    Args:
        batch_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProductBatchResult]
    """

    kwargs = _get_kwargs(
        batch_id=batch_id,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    batch_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> ProductBatchResult | None:
    """The stored answer of a product batch you sent, by its batch_id

     What POST /products/batches answered for this batch_id (item by item), with `created_at`, when that
    run happened. Reads only; nothing is applied. 404 when your organisation never sent a batch with
    this batch_id; 409 request_in_progress while its first run has not committed.

    Args:
        batch_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProductBatchResult
    """

    return sync_detailed(
        batch_id=batch_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    batch_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[ProductBatchResult]:
    """The stored answer of a product batch you sent, by its batch_id

     What POST /products/batches answered for this batch_id (item by item), with `created_at`, when that
    run happened. Reads only; nothing is applied. 404 when your organisation never sent a batch with
    this batch_id; 409 request_in_progress while its first run has not committed.

    Args:
        batch_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProductBatchResult]
    """

    kwargs = _get_kwargs(
        batch_id=batch_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    batch_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> ProductBatchResult | None:
    """The stored answer of a product batch you sent, by its batch_id

     What POST /products/batches answered for this batch_id (item by item), with `created_at`, when that
    run happened. Reads only; nothing is applied. 404 when your organisation never sent a batch with
    this batch_id; 409 request_in_progress while its first run has not committed.

    Args:
        batch_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProductBatchResult
    """

    return (
        await asyncio_detailed(
            batch_id=batch_id,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
