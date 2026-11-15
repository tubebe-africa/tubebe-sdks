# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stock_import_create import StockImportCreate
from ...models.stock_import_result import StockImportResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: StockImportCreate,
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
        "url": "/inventory/stock-imports",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> StockImportResult | None:
    if response.status_code == 200:
        response_200 = StockImportResult.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[StockImportResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: StockImportCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockImportResult]:
    """Import opening balances, stock counts or other movements from a CSV file (up to 500 rows). Each row
    is recorded, recognised as a duplicate, or rejected on its own, exactly like a movement batch

     For a spreadsheet: one row per stock movement, with a header row naming the columns (any order, any
    case): `quantity` (required), `product_id` or `sku` (one of your own products), `location_id` (or
    `location_id` for the whole file), `type` (default `count`, which sets the balance as of
    `occurred_at`: opening balances and stocktakes), `unit` (default the product's base unit),
    `direction` and `reason` (adjustments; `opening` and `stocktake` are reasons too), `batch` and
    `expiry_date`, `occurred_at`, `reference`, `note`, `order_id` (receipts) and `operation_id`. Every
    row is validated and applied as POST /inventory/movements with source `import`, in its own
    savepoint: a health product's rows need a GS1 batch and an expiry date except for a count, a resend
    is recognised, a reused operation_id is refused, and oversells, late counts and recalled batches
    raise exceptions. Without an operation_id column, each row's operation_id is `<import_id>-<row>`, so
    sending the same file again with the same import_id records nothing twice. A problem with the file
    itself (unknown or missing column, malformed CSV, no rows, more than 500 rows) refuses it whole with
    422 on `csv`. `reason` names what the file is (`opening` balances, a `stocktake`) for every count
    row without a reason of its own. With `Tubebe-Connection`, every movement records the connection it
    came through, as a movement batch does.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockImportCreate): A CSV file of stock movements (the text, UTF-8; a leading byte-
            order mark is ignored) and its defaults.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockImportResult]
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
    body: StockImportCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockImportResult | None:
    """Import opening balances, stock counts or other movements from a CSV file (up to 500 rows). Each row
    is recorded, recognised as a duplicate, or rejected on its own, exactly like a movement batch

     For a spreadsheet: one row per stock movement, with a header row naming the columns (any order, any
    case): `quantity` (required), `product_id` or `sku` (one of your own products), `location_id` (or
    `location_id` for the whole file), `type` (default `count`, which sets the balance as of
    `occurred_at`: opening balances and stocktakes), `unit` (default the product's base unit),
    `direction` and `reason` (adjustments; `opening` and `stocktake` are reasons too), `batch` and
    `expiry_date`, `occurred_at`, `reference`, `note`, `order_id` (receipts) and `operation_id`. Every
    row is validated and applied as POST /inventory/movements with source `import`, in its own
    savepoint: a health product's rows need a GS1 batch and an expiry date except for a count, a resend
    is recognised, a reused operation_id is refused, and oversells, late counts and recalled batches
    raise exceptions. Without an operation_id column, each row's operation_id is `<import_id>-<row>`, so
    sending the same file again with the same import_id records nothing twice. A problem with the file
    itself (unknown or missing column, malformed CSV, no rows, more than 500 rows) refuses it whole with
    422 on `csv`. `reason` names what the file is (`opening` balances, a `stocktake`) for every count
    row without a reason of its own. With `Tubebe-Connection`, every movement records the connection it
    came through, as a movement batch does.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockImportCreate): A CSV file of stock movements (the text, UTF-8; a leading byte-
            order mark is ignored) and its defaults.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockImportResult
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
    body: StockImportCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockImportResult]:
    """Import opening balances, stock counts or other movements from a CSV file (up to 500 rows). Each row
    is recorded, recognised as a duplicate, or rejected on its own, exactly like a movement batch

     For a spreadsheet: one row per stock movement, with a header row naming the columns (any order, any
    case): `quantity` (required), `product_id` or `sku` (one of your own products), `location_id` (or
    `location_id` for the whole file), `type` (default `count`, which sets the balance as of
    `occurred_at`: opening balances and stocktakes), `unit` (default the product's base unit),
    `direction` and `reason` (adjustments; `opening` and `stocktake` are reasons too), `batch` and
    `expiry_date`, `occurred_at`, `reference`, `note`, `order_id` (receipts) and `operation_id`. Every
    row is validated and applied as POST /inventory/movements with source `import`, in its own
    savepoint: a health product's rows need a GS1 batch and an expiry date except for a count, a resend
    is recognised, a reused operation_id is refused, and oversells, late counts and recalled batches
    raise exceptions. Without an operation_id column, each row's operation_id is `<import_id>-<row>`, so
    sending the same file again with the same import_id records nothing twice. A problem with the file
    itself (unknown or missing column, malformed CSV, no rows, more than 500 rows) refuses it whole with
    422 on `csv`. `reason` names what the file is (`opening` balances, a `stocktake`) for every count
    row without a reason of its own. With `Tubebe-Connection`, every movement records the connection it
    came through, as a movement batch does.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockImportCreate): A CSV file of stock movements (the text, UTF-8; a leading byte-
            order mark is ignored) and its defaults.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockImportResult]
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
    body: StockImportCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_connection: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> StockImportResult | None:
    """Import opening balances, stock counts or other movements from a CSV file (up to 500 rows). Each row
    is recorded, recognised as a duplicate, or rejected on its own, exactly like a movement batch

     For a spreadsheet: one row per stock movement, with a header row naming the columns (any order, any
    case): `quantity` (required), `product_id` or `sku` (one of your own products), `location_id` (or
    `location_id` for the whole file), `type` (default `count`, which sets the balance as of
    `occurred_at`: opening balances and stocktakes), `unit` (default the product's base unit),
    `direction` and `reason` (adjustments; `opening` and `stocktake` are reasons too), `batch` and
    `expiry_date`, `occurred_at`, `reference`, `note`, `order_id` (receipts) and `operation_id`. Every
    row is validated and applied as POST /inventory/movements with source `import`, in its own
    savepoint: a health product's rows need a GS1 batch and an expiry date except for a count, a resend
    is recognised, a reused operation_id is refused, and oversells, late counts and recalled batches
    raise exceptions. Without an operation_id column, each row's operation_id is `<import_id>-<row>`, so
    sending the same file again with the same import_id records nothing twice. A problem with the file
    itself (unknown or missing column, malformed CSV, no rows, more than 500 rows) refuses it whole with
    422 on `csv`. `reason` names what the file is (`opening` balances, a `stocktake`) for every count
    row without a reason of its own. With `Tubebe-Connection`, every movement records the connection it
    came through, as a movement batch does.

    Args:
        idempotency_key (str | Unset):
        tubebe_connection (str | Unset):
        tubebe_version (str | Unset):
        body (StockImportCreate): A CSV file of stock movements (the text, UTF-8; a leading byte-
            order mark is ignored) and its defaults.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockImportResult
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
