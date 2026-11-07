# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.billing_document_list import BillingDocumentList
from ...models.list_billing_documents_kind import (
    ListBillingDocumentsKind,
)
from ...models.list_billing_documents_status import (
    ListBillingDocumentsStatus,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListBillingDocumentsStatus | Unset = UNSET,
    kind: ListBillingDocumentsKind | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind

    params["kind"] = json_kind

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/billing/documents",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BillingDocumentList | None:
    if response.status_code == 200:
        response_200 = BillingDocumentList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BillingDocumentList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListBillingDocumentsStatus | Unset = UNSET,
    kind: ListBillingDocumentsKind | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[BillingDocumentList]:
    """The charge breakdowns behind Tubebe's invoices to your organisation (monthly and threshold closes),
    oldest first

     Each billing document breaks down one Tubebe invoice; the invoices themselves are at GET /invoices
    (you are their buyer), with their legal and eTIMS status. Errors: 403 mode_disabled while
    billing_accounts_enabled is off (production: off).

    Args:
        status (ListBillingDocumentsStatus | Unset):
        kind (ListBillingDocumentsKind | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BillingDocumentList]
    """

    kwargs = _get_kwargs(
        status=status,
        kind=kind,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    status: ListBillingDocumentsStatus | Unset = UNSET,
    kind: ListBillingDocumentsKind | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> BillingDocumentList | None:
    """The charge breakdowns behind Tubebe's invoices to your organisation (monthly and threshold closes),
    oldest first

     Each billing document breaks down one Tubebe invoice; the invoices themselves are at GET /invoices
    (you are their buyer), with their legal and eTIMS status. Errors: 403 mode_disabled while
    billing_accounts_enabled is off (production: off).

    Args:
        status (ListBillingDocumentsStatus | Unset):
        kind (ListBillingDocumentsKind | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BillingDocumentList
    """

    return sync_detailed(
        client=client,
        status=status,
        kind=kind,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListBillingDocumentsStatus | Unset = UNSET,
    kind: ListBillingDocumentsKind | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[BillingDocumentList]:
    """The charge breakdowns behind Tubebe's invoices to your organisation (monthly and threshold closes),
    oldest first

     Each billing document breaks down one Tubebe invoice; the invoices themselves are at GET /invoices
    (you are their buyer), with their legal and eTIMS status. Errors: 403 mode_disabled while
    billing_accounts_enabled is off (production: off).

    Args:
        status (ListBillingDocumentsStatus | Unset):
        kind (ListBillingDocumentsKind | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BillingDocumentList]
    """

    kwargs = _get_kwargs(
        status=status,
        kind=kind,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListBillingDocumentsStatus | Unset = UNSET,
    kind: ListBillingDocumentsKind | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> BillingDocumentList | None:
    """The charge breakdowns behind Tubebe's invoices to your organisation (monthly and threshold closes),
    oldest first

     Each billing document breaks down one Tubebe invoice; the invoices themselves are at GET /invoices
    (you are their buyer), with their legal and eTIMS status. Errors: 403 mode_disabled while
    billing_accounts_enabled is off (production: off).

    Args:
        status (ListBillingDocumentsStatus | Unset):
        kind (ListBillingDocumentsKind | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BillingDocumentList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            kind=kind,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
