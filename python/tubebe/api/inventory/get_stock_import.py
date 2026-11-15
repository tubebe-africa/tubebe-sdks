# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stock_import_result import StockImportResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    import_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/inventory/stock-imports/{import_id}".format(
            import_id=quote(str(import_id), safe=""),
        ),
    }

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
    import_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockImportResult]:
    """The stored answer of a stock import you sent, by its import_id

     What POST /inventory/stock-imports answered the last time a file was sent under this import_id (row
    by row), with `created_at`, when that run happened. Reads only; nothing is applied. 404 when your
    organisation never sent an import with this import_id.

    Args:
        import_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockImportResult]
    """

    kwargs = _get_kwargs(
        import_id=import_id,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    import_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> StockImportResult | None:
    """The stored answer of a stock import you sent, by its import_id

     What POST /inventory/stock-imports answered the last time a file was sent under this import_id (row
    by row), with `created_at`, when that run happened. Reads only; nothing is applied. 404 when your
    organisation never sent an import with this import_id.

    Args:
        import_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockImportResult
    """

    return sync_detailed(
        import_id=import_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    import_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[StockImportResult]:
    """The stored answer of a stock import you sent, by its import_id

     What POST /inventory/stock-imports answered the last time a file was sent under this import_id (row
    by row), with `created_at`, when that run happened. Reads only; nothing is applied. 404 when your
    organisation never sent an import with this import_id.

    Args:
        import_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StockImportResult]
    """

    kwargs = _get_kwargs(
        import_id=import_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    import_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> StockImportResult | None:
    """The stored answer of a stock import you sent, by its import_id

     What POST /inventory/stock-imports answered the last time a file was sent under this import_id (row
    by row), with `created_at`, when that run happened. Reads only; nothing is applied. 404 when your
    organisation never sent an import with this import_id.

    Args:
        import_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StockImportResult
    """

    return (
        await asyncio_detailed(
            import_id=import_id,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
