# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.imported_item import ImportedItem
from ...models.imported_item_approval import ImportedItemApproval
from ...types import UNSET, Response, Unset


def _get_kwargs(
    imported_item_id: str,
    *,
    body: ImportedItemApproval,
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
        "url": "/e-invoicing/imported-items/{imported_item_id}/approve".format(
            imported_item_id=quote(str(imported_item_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ImportedItem | None:
    if response.status_code == 202:
        response_202 = ImportedItem.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ImportedItem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    imported_item_id: str,
    *,
    client: AuthenticatedClient,
    body: ImportedItemApproval,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ImportedItem]:
    """Approve an imported item to one of your products (sent to KRA; stock received once KRA accepts)

     The product needs its registered eTIMS item code and classification, and its base unit must be KRA's
    quantity unit (422 otherwise). Once KRA accepts, the quantity is received into stock (source system)
    at the outlet mapped to your KRA branch; without a mapped outlet stock_receipt is no_location and
    nothing is guessed. 409 decided_at_kra when KRA already shows the line approved or cancelled. One
    decision, one action: it is final, never a second approval. Repeating the same decision answers the
    row as it stands; a different one is 409 goods_already_decided. 403 etims_not_enabled while eTIMS is
    off for you.

    Args:
        imported_item_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ImportedItemApproval):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ImportedItem]
    """

    kwargs = _get_kwargs(
        imported_item_id=imported_item_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    imported_item_id: str,
    *,
    client: AuthenticatedClient,
    body: ImportedItemApproval,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ImportedItem | None:
    """Approve an imported item to one of your products (sent to KRA; stock received once KRA accepts)

     The product needs its registered eTIMS item code and classification, and its base unit must be KRA's
    quantity unit (422 otherwise). Once KRA accepts, the quantity is received into stock (source system)
    at the outlet mapped to your KRA branch; without a mapped outlet stock_receipt is no_location and
    nothing is guessed. 409 decided_at_kra when KRA already shows the line approved or cancelled. One
    decision, one action: it is final, never a second approval. Repeating the same decision answers the
    row as it stands; a different one is 409 goods_already_decided. 403 etims_not_enabled while eTIMS is
    off for you.

    Args:
        imported_item_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ImportedItemApproval):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ImportedItem
    """

    return sync_detailed(
        imported_item_id=imported_item_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    imported_item_id: str,
    *,
    client: AuthenticatedClient,
    body: ImportedItemApproval,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ImportedItem]:
    """Approve an imported item to one of your products (sent to KRA; stock received once KRA accepts)

     The product needs its registered eTIMS item code and classification, and its base unit must be KRA's
    quantity unit (422 otherwise). Once KRA accepts, the quantity is received into stock (source system)
    at the outlet mapped to your KRA branch; without a mapped outlet stock_receipt is no_location and
    nothing is guessed. 409 decided_at_kra when KRA already shows the line approved or cancelled. One
    decision, one action: it is final, never a second approval. Repeating the same decision answers the
    row as it stands; a different one is 409 goods_already_decided. 403 etims_not_enabled while eTIMS is
    off for you.

    Args:
        imported_item_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ImportedItemApproval):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ImportedItem]
    """

    kwargs = _get_kwargs(
        imported_item_id=imported_item_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    imported_item_id: str,
    *,
    client: AuthenticatedClient,
    body: ImportedItemApproval,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ImportedItem | None:
    """Approve an imported item to one of your products (sent to KRA; stock received once KRA accepts)

     The product needs its registered eTIMS item code and classification, and its base unit must be KRA's
    quantity unit (422 otherwise). Once KRA accepts, the quantity is received into stock (source system)
    at the outlet mapped to your KRA branch; without a mapped outlet stock_receipt is no_location and
    nothing is guessed. 409 decided_at_kra when KRA already shows the line approved or cancelled. One
    decision, one action: it is final, never a second approval. Repeating the same decision answers the
    row as it stands; a different one is 409 goods_already_decided. 403 etims_not_enabled while eTIMS is
    off for you.

    Args:
        imported_item_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (ImportedItemApproval):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ImportedItem
    """

    return (
        await asyncio_detailed(
            imported_item_id=imported_item_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
