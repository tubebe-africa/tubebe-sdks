# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recall import Recall
from ...models.recall_create import RecallCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RecallCreate,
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
        "url": "/recalls",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Recall | None:
    if response.status_code == 201:
        response_201 = Recall.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Recall]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RecallCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Recall]:
    """Recall batches of one of your products (emits recall.issued)

     Only the brand owner of the GTIN recalls: the product must be yours, with a GTIN; the first recall
    or serial pool registers the GTIN to your organisation, and a GTIN another organisation holds is
    refused with 409 gtin_registered_elsewhere. While the recall is active, every verification of a pack
    of a recalled batch is invalid (verdict do_not_use, reason recalled); order lines and despatch lines
    naming the batch are refused (batch_recalled), except a shipment back to you; stock movements that
    keep it in circulation raise a recalled_batch inventory exception. Nobody's stock is changed.
    recall.issued goes to you and to every participant with a record of a recalled batch (stock
    movements, order lines, despatch lines, verifications). Issuing a recall is a safety action: it
    stays available when your account is suspended or terminated (every other write, including
    withdrawing a recall, is refused with 403 account_suspended or account_terminated).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (RecallCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Recall]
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
    body: RecallCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Recall | None:
    """Recall batches of one of your products (emits recall.issued)

     Only the brand owner of the GTIN recalls: the product must be yours, with a GTIN; the first recall
    or serial pool registers the GTIN to your organisation, and a GTIN another organisation holds is
    refused with 409 gtin_registered_elsewhere. While the recall is active, every verification of a pack
    of a recalled batch is invalid (verdict do_not_use, reason recalled); order lines and despatch lines
    naming the batch are refused (batch_recalled), except a shipment back to you; stock movements that
    keep it in circulation raise a recalled_batch inventory exception. Nobody's stock is changed.
    recall.issued goes to you and to every participant with a record of a recalled batch (stock
    movements, order lines, despatch lines, verifications). Issuing a recall is a safety action: it
    stays available when your account is suspended or terminated (every other write, including
    withdrawing a recall, is refused with 403 account_suspended or account_terminated).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (RecallCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Recall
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
    body: RecallCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Recall]:
    """Recall batches of one of your products (emits recall.issued)

     Only the brand owner of the GTIN recalls: the product must be yours, with a GTIN; the first recall
    or serial pool registers the GTIN to your organisation, and a GTIN another organisation holds is
    refused with 409 gtin_registered_elsewhere. While the recall is active, every verification of a pack
    of a recalled batch is invalid (verdict do_not_use, reason recalled); order lines and despatch lines
    naming the batch are refused (batch_recalled), except a shipment back to you; stock movements that
    keep it in circulation raise a recalled_batch inventory exception. Nobody's stock is changed.
    recall.issued goes to you and to every participant with a record of a recalled batch (stock
    movements, order lines, despatch lines, verifications). Issuing a recall is a safety action: it
    stays available when your account is suspended or terminated (every other write, including
    withdrawing a recall, is refused with 403 account_suspended or account_terminated).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (RecallCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Recall]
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
    body: RecallCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Recall | None:
    """Recall batches of one of your products (emits recall.issued)

     Only the brand owner of the GTIN recalls: the product must be yours, with a GTIN; the first recall
    or serial pool registers the GTIN to your organisation, and a GTIN another organisation holds is
    refused with 409 gtin_registered_elsewhere. While the recall is active, every verification of a pack
    of a recalled batch is invalid (verdict do_not_use, reason recalled); order lines and despatch lines
    naming the batch are refused (batch_recalled), except a shipment back to you; stock movements that
    keep it in circulation raise a recalled_batch inventory exception. Nobody's stock is changed.
    recall.issued goes to you and to every participant with a record of a recalled batch (stock
    movements, order lines, despatch lines, verifications). Issuing a recall is a safety action: it
    stays available when your account is suspended or terminated (every other write, including
    withdrawing a recall, is refused with 403 account_suspended or account_terminated).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (RecallCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Recall
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
