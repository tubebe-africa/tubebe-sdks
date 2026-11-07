# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.product_batch import ProductBatch
from ...models.product_batch_result import ProductBatchResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ProductBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_connection, Unset):
        headers["Tubebe-Connection"] = tubebe_connection

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/products/batches",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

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
    *,
    client: AuthenticatedClient,
    body: ProductBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ProductBatchResult]:
    """Create or update up to 500 products in one call (a catalogue import). Each item is created, updated,
    left unchanged or rejected on its own; one bad item never blocks the rest

     For a catalogue spreadsheet: one ProductCreate per row, validated exactly as POST /products
    validates it (GTIN check digit, health product rules, custom fields). Each item runs in its own
    savepoint. In `create` mode every item creates a product, and an SKU you already use is rejected
    with `duplicate_sku`. In `upsert` mode every item needs an `sku`: when one of your own products has
    it, the fields the item gives replace that product's editable fields (those of PATCH
    /products/{product_id}; `gtin` and `base_unit` cannot change, and a field the item omits is left as
    it is), or the item is `unchanged` when it would change nothing; otherwise the product is created.
    Another organisation's product is never matched. Created and updated products emit product.created
    and product.updated as the single operations do; unchanged and rejected items emit nothing.
    Repeating a call: the Idempotency-Key replays the stored answer, and a `batch_id` already used for
    the same batch answers that run's results without applying anything again (the same batch_id with
    different content is refused with `batch_id_reused`). The request is at most 1 MiB.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (ProductBatch): A catalogue import (POST /products/batches). Each item is applied on
            its own, in order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProductBatchResult]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_connection=tubebe_connection,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: ProductBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ProductBatchResult | None:
    """Create or update up to 500 products in one call (a catalogue import). Each item is created, updated,
    left unchanged or rejected on its own; one bad item never blocks the rest

     For a catalogue spreadsheet: one ProductCreate per row, validated exactly as POST /products
    validates it (GTIN check digit, health product rules, custom fields). Each item runs in its own
    savepoint. In `create` mode every item creates a product, and an SKU you already use is rejected
    with `duplicate_sku`. In `upsert` mode every item needs an `sku`: when one of your own products has
    it, the fields the item gives replace that product's editable fields (those of PATCH
    /products/{product_id}; `gtin` and `base_unit` cannot change, and a field the item omits is left as
    it is), or the item is `unchanged` when it would change nothing; otherwise the product is created.
    Another organisation's product is never matched. Created and updated products emit product.created
    and product.updated as the single operations do; unchanged and rejected items emit nothing.
    Repeating a call: the Idempotency-Key replays the stored answer, and a `batch_id` already used for
    the same batch answers that run's results without applying anything again (the same batch_id with
    different content is refused with `batch_id_reused`). The request is at most 1 MiB.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (ProductBatch): A catalogue import (POST /products/batches). Each item is applied on
            its own, in order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProductBatchResult
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_connection=tubebe_connection,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ProductBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ProductBatchResult]:
    """Create or update up to 500 products in one call (a catalogue import). Each item is created, updated,
    left unchanged or rejected on its own; one bad item never blocks the rest

     For a catalogue spreadsheet: one ProductCreate per row, validated exactly as POST /products
    validates it (GTIN check digit, health product rules, custom fields). Each item runs in its own
    savepoint. In `create` mode every item creates a product, and an SKU you already use is rejected
    with `duplicate_sku`. In `upsert` mode every item needs an `sku`: when one of your own products has
    it, the fields the item gives replace that product's editable fields (those of PATCH
    /products/{product_id}; `gtin` and `base_unit` cannot change, and a field the item omits is left as
    it is), or the item is `unchanged` when it would change nothing; otherwise the product is created.
    Another organisation's product is never matched. Created and updated products emit product.created
    and product.updated as the single operations do; unchanged and rejected items emit nothing.
    Repeating a call: the Idempotency-Key replays the stored answer, and a `batch_id` already used for
    the same batch answers that run's results without applying anything again (the same batch_id with
    different content is refused with `batch_id_reused`). The request is at most 1 MiB.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (ProductBatch): A catalogue import (POST /products/batches). Each item is applied on
            its own, in order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProductBatchResult]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        tubebe_connection=tubebe_connection,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ProductBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ProductBatchResult | None:
    """Create or update up to 500 products in one call (a catalogue import). Each item is created, updated,
    left unchanged or rejected on its own; one bad item never blocks the rest

     For a catalogue spreadsheet: one ProductCreate per row, validated exactly as POST /products
    validates it (GTIN check digit, health product rules, custom fields). Each item runs in its own
    savepoint. In `create` mode every item creates a product, and an SKU you already use is rejected
    with `duplicate_sku`. In `upsert` mode every item needs an `sku`: when one of your own products has
    it, the fields the item gives replace that product's editable fields (those of PATCH
    /products/{product_id}; `gtin` and `base_unit` cannot change, and a field the item omits is left as
    it is), or the item is `unchanged` when it would change nothing; otherwise the product is created.
    Another organisation's product is never matched. Created and updated products emit product.created
    and product.updated as the single operations do; unchanged and rejected items emit nothing.
    Repeating a call: the Idempotency-Key replays the stored answer, and a `batch_id` already used for
    the same batch answers that run's results without applying anything again (the same batch_id with
    different content is refused with `batch_id_reused`). The request is at most 1 MiB.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (ProductBatch): A catalogue import (POST /products/batches). Each item is applied on
            its own, in order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProductBatchResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_connection=tubebe_connection,
            tubebe_version=tubebe_version,
        )
    ).parsed
