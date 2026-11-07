# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.offer_batch import OfferBatch
from ...models.offer_batch_result import OfferBatchResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: OfferBatch,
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
        "url": "/offers/batches",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> OfferBatchResult | None:
    if response.status_code == 200:
        response_200 = OfferBatchResult.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[OfferBatchResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: OfferBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[OfferBatchResult]:
    """Publish up to 500 offers in one call (a price list import). Each item is created or rejected on its
    own; one bad item never blocks the rest

     For a price list spreadsheet: one offer per row, naming its product by `product_id` or by `sku`
    (exactly one; an SKU is looked up among your own products, `unknown_sku` otherwise), validated
    exactly as POST /offers validates it. Each item runs in its own savepoint and emits offer.published
    as POST /offers does. Repeating a call: the Idempotency-Key replays the stored answer, and a
    `batch_id` already used for the same batch answers that run's results without publishing anything
    again (the same batch_id with different content is refused with `batch_id_reused`). The request is
    at most 1 MiB.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OfferBatch): A price list import (POST /offers/batches). Each item is applied on its
            own, in order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OfferBatchResult]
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
    body: OfferBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> OfferBatchResult | None:
    """Publish up to 500 offers in one call (a price list import). Each item is created or rejected on its
    own; one bad item never blocks the rest

     For a price list spreadsheet: one offer per row, naming its product by `product_id` or by `sku`
    (exactly one; an SKU is looked up among your own products, `unknown_sku` otherwise), validated
    exactly as POST /offers validates it. Each item runs in its own savepoint and emits offer.published
    as POST /offers does. Repeating a call: the Idempotency-Key replays the stored answer, and a
    `batch_id` already used for the same batch answers that run's results without publishing anything
    again (the same batch_id with different content is refused with `batch_id_reused`). The request is
    at most 1 MiB.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OfferBatch): A price list import (POST /offers/batches). Each item is applied on its
            own, in order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OfferBatchResult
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
    body: OfferBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[OfferBatchResult]:
    """Publish up to 500 offers in one call (a price list import). Each item is created or rejected on its
    own; one bad item never blocks the rest

     For a price list spreadsheet: one offer per row, naming its product by `product_id` or by `sku`
    (exactly one; an SKU is looked up among your own products, `unknown_sku` otherwise), validated
    exactly as POST /offers validates it. Each item runs in its own savepoint and emits offer.published
    as POST /offers does. Repeating a call: the Idempotency-Key replays the stored answer, and a
    `batch_id` already used for the same batch answers that run's results without publishing anything
    again (the same batch_id with different content is refused with `batch_id_reused`). The request is
    at most 1 MiB.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OfferBatch): A price list import (POST /offers/batches). Each item is applied on its
            own, in order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OfferBatchResult]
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
    body: OfferBatch,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> OfferBatchResult | None:
    """Publish up to 500 offers in one call (a price list import). Each item is created or rejected on its
    own; one bad item never blocks the rest

     For a price list spreadsheet: one offer per row, naming its product by `product_id` or by `sku`
    (exactly one; an SKU is looked up among your own products, `unknown_sku` otherwise), validated
    exactly as POST /offers validates it. Each item runs in its own savepoint and emits offer.published
    as POST /offers does. Repeating a call: the Idempotency-Key replays the stored answer, and a
    `batch_id` already used for the same batch answers that run's results without publishing anything
    again (the same batch_id with different content is refused with `batch_id_reused`). The request is
    at most 1 MiB.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OfferBatch): A price list import (POST /offers/batches). Each item is applied on its
            own, in order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OfferBatchResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
