# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.billing_document import BillingDocument
from ...types import UNSET, Response, Unset


def _get_kwargs(
    billing_document_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/billing/documents/{billing_document_id}".format(
            billing_document_id=quote(str(billing_document_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BillingDocument | None:
    if response.status_code == 200:
        response_200 = BillingDocument.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BillingDocument]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    billing_document_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[BillingDocument]:
    """One billing document with every charge on it; its invoice is GET /invoices/{invoice_id}

     Errors: 403 mode_disabled while billing_accounts_enabled is off (production: off). 404 not_found.

    Args:
        billing_document_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BillingDocument]
    """

    kwargs = _get_kwargs(
        billing_document_id=billing_document_id,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    billing_document_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> BillingDocument | None:
    """One billing document with every charge on it; its invoice is GET /invoices/{invoice_id}

     Errors: 403 mode_disabled while billing_accounts_enabled is off (production: off). 404 not_found.

    Args:
        billing_document_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BillingDocument
    """

    return sync_detailed(
        billing_document_id=billing_document_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    billing_document_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[BillingDocument]:
    """One billing document with every charge on it; its invoice is GET /invoices/{invoice_id}

     Errors: 403 mode_disabled while billing_accounts_enabled is off (production: off). 404 not_found.

    Args:
        billing_document_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BillingDocument]
    """

    kwargs = _get_kwargs(
        billing_document_id=billing_document_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    billing_document_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> BillingDocument | None:
    """One billing document with every charge on it; its invoice is GET /invoices/{invoice_id}

     Errors: 403 mode_disabled while billing_accounts_enabled is off (production: off). 404 not_found.

    Args:
        billing_document_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BillingDocument
    """

    return (
        await asyncio_detailed(
            billing_document_id=billing_document_id,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
