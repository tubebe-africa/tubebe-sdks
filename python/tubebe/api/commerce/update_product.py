# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.product import Product
from ...models.product_update import ProductUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    product_id: str,
    *,
    body: ProductUpdate,
    if_match: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_connection, Unset):
        headers["Tubebe-Connection"] = tubebe_connection

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/products/{product_id}".format(
            product_id=quote(str(product_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Product | None:
    if response.status_code == 200:
        response_200 = Product.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Product]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient,
    body: ProductUpdate,
    if_match: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Product]:
    """Update a product

    Args:
        product_id (str):
        if_match (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (ProductUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Product]
    """

    kwargs = _get_kwargs(
        product_id=product_id,
        body=body,
        if_match=if_match,
        tubebe_connection=tubebe_connection,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    product_id: str,
    *,
    client: AuthenticatedClient,
    body: ProductUpdate,
    if_match: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Product | None:
    """Update a product

    Args:
        product_id (str):
        if_match (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (ProductUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Product
    """

    return sync_detailed(
        product_id=product_id,
        client=client,
        body=body,
        if_match=if_match,
        tubebe_connection=tubebe_connection,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient,
    body: ProductUpdate,
    if_match: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Product]:
    """Update a product

    Args:
        product_id (str):
        if_match (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (ProductUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Product]
    """

    kwargs = _get_kwargs(
        product_id=product_id,
        body=body,
        if_match=if_match,
        tubebe_connection=tubebe_connection,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    product_id: str,
    *,
    client: AuthenticatedClient,
    body: ProductUpdate,
    if_match: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Product | None:
    """Update a product

    Args:
        product_id (str):
        if_match (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (ProductUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Product
    """

    return (
        await asyncio_detailed(
            product_id=product_id,
            client=client,
            body=body,
            if_match=if_match,
            tubebe_connection=tubebe_connection,
            tubebe_version=tubebe_version,
        )
    ).parsed
