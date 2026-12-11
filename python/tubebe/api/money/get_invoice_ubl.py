# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from io import BytesIO
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    invoice_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/invoices/{invoice_id}/ubl".format(
            invoice_id=quote(str(invoice_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> File | None:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[File]:
    """Download the invoice as a UBL 2.1 document, with its eTIMS references (export, Network Rulebook
    NR-13.1)

     The issued invoice as a UBL 2.1 `Invoice`, or the credit note as a `CreditNote`, as an XML
    attachment. It is rendered by the same template and renderer as the connectors' `invoice.issued`
    documents (the newest stable `ubl-2.1/Invoice/out` or `ubl-2.1/CreditNote/out` in GET /mapping-
    templates; mapping in the developer docs, UBL 2.1), schema-valid against OASIS UBL 2.1, with
    `cbc:CustomizationID` `urn:tubebe.africa:ubl-2.1:<document>:1.0` (not validated against Peppol BIS).
    It carries the eTIMS fiscal references as `cac:AdditionalDocumentReference` (control-unit invoice
    number with the KRA QR link, sdcId, rcptNo, totRcptNo, invcNo, intrlData, rcptSign, mrcNo, pmtTyCd)
    once KRA has validated the invoice, and both parties' PINs as the invoice was issued with them. Each
    party has its names and country; your own organisation also its GLN, registration number and
    registered address, never the other party's. Lines name their order by PO number and the product by
    SKU and GTIN where you can see the product. For the invoice's seller and buyer only. Export is free
    (NR-13.1). 409 invalid_state for a draft, a void invoice or one the tax authority rejected (not tax
    documents); 422 validation_failed when the template cannot carry a value of the invoice (each
    refusal code in `errors`); nothing is rendered in part.

    Args:
        invoice_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> File | None:
    """Download the invoice as a UBL 2.1 document, with its eTIMS references (export, Network Rulebook
    NR-13.1)

     The issued invoice as a UBL 2.1 `Invoice`, or the credit note as a `CreditNote`, as an XML
    attachment. It is rendered by the same template and renderer as the connectors' `invoice.issued`
    documents (the newest stable `ubl-2.1/Invoice/out` or `ubl-2.1/CreditNote/out` in GET /mapping-
    templates; mapping in the developer docs, UBL 2.1), schema-valid against OASIS UBL 2.1, with
    `cbc:CustomizationID` `urn:tubebe.africa:ubl-2.1:<document>:1.0` (not validated against Peppol BIS).
    It carries the eTIMS fiscal references as `cac:AdditionalDocumentReference` (control-unit invoice
    number with the KRA QR link, sdcId, rcptNo, totRcptNo, invcNo, intrlData, rcptSign, mrcNo, pmtTyCd)
    once KRA has validated the invoice, and both parties' PINs as the invoice was issued with them. Each
    party has its names and country; your own organisation also its GLN, registration number and
    registered address, never the other party's. Lines name their order by PO number and the product by
    SKU and GTIN where you can see the product. For the invoice's seller and buyer only. Export is free
    (NR-13.1). 409 invalid_state for a draft, a void invoice or one the tax authority rejected (not tax
    documents); 422 validation_failed when the template cannot carry a value of the invoice (each
    refusal code in `errors`); nothing is rendered in part.

    Args:
        invoice_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return sync_detailed(
        invoice_id=invoice_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[File]:
    """Download the invoice as a UBL 2.1 document, with its eTIMS references (export, Network Rulebook
    NR-13.1)

     The issued invoice as a UBL 2.1 `Invoice`, or the credit note as a `CreditNote`, as an XML
    attachment. It is rendered by the same template and renderer as the connectors' `invoice.issued`
    documents (the newest stable `ubl-2.1/Invoice/out` or `ubl-2.1/CreditNote/out` in GET /mapping-
    templates; mapping in the developer docs, UBL 2.1), schema-valid against OASIS UBL 2.1, with
    `cbc:CustomizationID` `urn:tubebe.africa:ubl-2.1:<document>:1.0` (not validated against Peppol BIS).
    It carries the eTIMS fiscal references as `cac:AdditionalDocumentReference` (control-unit invoice
    number with the KRA QR link, sdcId, rcptNo, totRcptNo, invcNo, intrlData, rcptSign, mrcNo, pmtTyCd)
    once KRA has validated the invoice, and both parties' PINs as the invoice was issued with them. Each
    party has its names and country; your own organisation also its GLN, registration number and
    registered address, never the other party's. Lines name their order by PO number and the product by
    SKU and GTIN where you can see the product. For the invoice's seller and buyer only. Export is free
    (NR-13.1). 409 invalid_state for a draft, a void invoice or one the tax authority rejected (not tax
    documents); 422 validation_failed when the template cannot carry a value of the invoice (each
    refusal code in `errors`); nothing is rendered in part.

    Args:
        invoice_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> File | None:
    """Download the invoice as a UBL 2.1 document, with its eTIMS references (export, Network Rulebook
    NR-13.1)

     The issued invoice as a UBL 2.1 `Invoice`, or the credit note as a `CreditNote`, as an XML
    attachment. It is rendered by the same template and renderer as the connectors' `invoice.issued`
    documents (the newest stable `ubl-2.1/Invoice/out` or `ubl-2.1/CreditNote/out` in GET /mapping-
    templates; mapping in the developer docs, UBL 2.1), schema-valid against OASIS UBL 2.1, with
    `cbc:CustomizationID` `urn:tubebe.africa:ubl-2.1:<document>:1.0` (not validated against Peppol BIS).
    It carries the eTIMS fiscal references as `cac:AdditionalDocumentReference` (control-unit invoice
    number with the KRA QR link, sdcId, rcptNo, totRcptNo, invcNo, intrlData, rcptSign, mrcNo, pmtTyCd)
    once KRA has validated the invoice, and both parties' PINs as the invoice was issued with them. Each
    party has its names and country; your own organisation also its GLN, registration number and
    registered address, never the other party's. Lines name their order by PO number and the product by
    SKU and GTIN where you can see the product. For the invoice's seller and buyer only. Export is free
    (NR-13.1). 409 invalid_state for a draft, a void invoice or one the tax authority rejected (not tax
    documents); 422 validation_failed when the template cannot carry a value of the invoice (each
    refusal code in `errors`); nothing is rendered in part.

    Args:
        invoice_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return (
        await asyncio_detailed(
            invoice_id=invoice_id,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
