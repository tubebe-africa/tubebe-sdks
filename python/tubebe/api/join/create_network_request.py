# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.network_request_create import NetworkRequestCreate
from ...models.network_request_receipt import NetworkRequestReceipt
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: NetworkRequestCreate,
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
        "url": "/network-requests",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> NetworkRequestReceipt | None:
    if response.status_code == 202:
        response_202 = NetworkRequestReceipt.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[NetworkRequestReceipt]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkRequestCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[NetworkRequestReceipt]:
    """Ask to join the Tubebe network (no account needed)

     Public and unauthenticated: the "Join the network" form, for every participant: manufacturers,
    producers, consolidators, distributors, wholesalers, retailers, exporters and importers, freight
    forwarders, warehouses, transporters and 3PLs, banks and lenders, insurers, regulators, government
    and trade bodies, and auditors (an organisation may select several roles). Limited to 5 per hour per
    network (429 with Retry-After). The answer is always 202 with the same receipt, whether the request
    is new or a duplicate: it never says whether a business or an e-mail is known. Submitting grants
    nothing (no organisation, account, invitation, Trade Address, credential, verified status, credit,
    access or price): a person at Tubebe reviews every request (banks, lenders, insurers, regulators,
    government and trade bodies and auditors in a regulated review) and replies. The server recomputes
    the recommendation the preview showed from the same answers and stores it. Version 1 bodies
    (business_type, areas_served, monthly_orders_band) are still accepted. At most 32 KiB, plain text,
    no uploads, no revenue, no identity documents; the scale measures are self-declared bands. For a J10
    ("Build on Tubebe") recommendation, in the sandbox while partner_journey_enabled is on too, the
    receipt carries a single-use hand-off token (handoff, shown once; Cache-Control no-store) that the
    website puts in the URL fragment of its "Continue on the developer portal" link. While
    network_join_enabled is off this operation answers 404 exactly as an unknown path (text, not a
    problem), before any authentication or database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (NetworkRequestCreate): Version 2 sends stakeholder_roles (then contact_title is
            required); a version 1 body (business_type, areas_served, monthly_orders_band) is still
            accepted. The profile fields are NetworkProfile's.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkRequestReceipt]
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
    client: AuthenticatedClient | Client,
    body: NetworkRequestCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> NetworkRequestReceipt | None:
    """Ask to join the Tubebe network (no account needed)

     Public and unauthenticated: the "Join the network" form, for every participant: manufacturers,
    producers, consolidators, distributors, wholesalers, retailers, exporters and importers, freight
    forwarders, warehouses, transporters and 3PLs, banks and lenders, insurers, regulators, government
    and trade bodies, and auditors (an organisation may select several roles). Limited to 5 per hour per
    network (429 with Retry-After). The answer is always 202 with the same receipt, whether the request
    is new or a duplicate: it never says whether a business or an e-mail is known. Submitting grants
    nothing (no organisation, account, invitation, Trade Address, credential, verified status, credit,
    access or price): a person at Tubebe reviews every request (banks, lenders, insurers, regulators,
    government and trade bodies and auditors in a regulated review) and replies. The server recomputes
    the recommendation the preview showed from the same answers and stores it. Version 1 bodies
    (business_type, areas_served, monthly_orders_band) are still accepted. At most 32 KiB, plain text,
    no uploads, no revenue, no identity documents; the scale measures are self-declared bands. For a J10
    ("Build on Tubebe") recommendation, in the sandbox while partner_journey_enabled is on too, the
    receipt carries a single-use hand-off token (handoff, shown once; Cache-Control no-store) that the
    website puts in the URL fragment of its "Continue on the developer portal" link. While
    network_join_enabled is off this operation answers 404 exactly as an unknown path (text, not a
    problem), before any authentication or database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (NetworkRequestCreate): Version 2 sends stakeholder_roles (then contact_title is
            required); a version 1 body (business_type, areas_served, monthly_orders_band) is still
            accepted. The profile fields are NetworkProfile's.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkRequestReceipt
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkRequestCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[NetworkRequestReceipt]:
    """Ask to join the Tubebe network (no account needed)

     Public and unauthenticated: the "Join the network" form, for every participant: manufacturers,
    producers, consolidators, distributors, wholesalers, retailers, exporters and importers, freight
    forwarders, warehouses, transporters and 3PLs, banks and lenders, insurers, regulators, government
    and trade bodies, and auditors (an organisation may select several roles). Limited to 5 per hour per
    network (429 with Retry-After). The answer is always 202 with the same receipt, whether the request
    is new or a duplicate: it never says whether a business or an e-mail is known. Submitting grants
    nothing (no organisation, account, invitation, Trade Address, credential, verified status, credit,
    access or price): a person at Tubebe reviews every request (banks, lenders, insurers, regulators,
    government and trade bodies and auditors in a regulated review) and replies. The server recomputes
    the recommendation the preview showed from the same answers and stores it. Version 1 bodies
    (business_type, areas_served, monthly_orders_band) are still accepted. At most 32 KiB, plain text,
    no uploads, no revenue, no identity documents; the scale measures are self-declared bands. For a J10
    ("Build on Tubebe") recommendation, in the sandbox while partner_journey_enabled is on too, the
    receipt carries a single-use hand-off token (handoff, shown once; Cache-Control no-store) that the
    website puts in the URL fragment of its "Continue on the developer portal" link. While
    network_join_enabled is off this operation answers 404 exactly as an unknown path (text, not a
    problem), before any authentication or database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (NetworkRequestCreate): Version 2 sends stakeholder_roles (then contact_title is
            required); a version 1 body (business_type, areas_served, monthly_orders_band) is still
            accepted. The profile fields are NetworkProfile's.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkRequestReceipt]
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
    client: AuthenticatedClient | Client,
    body: NetworkRequestCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> NetworkRequestReceipt | None:
    """Ask to join the Tubebe network (no account needed)

     Public and unauthenticated: the "Join the network" form, for every participant: manufacturers,
    producers, consolidators, distributors, wholesalers, retailers, exporters and importers, freight
    forwarders, warehouses, transporters and 3PLs, banks and lenders, insurers, regulators, government
    and trade bodies, and auditors (an organisation may select several roles). Limited to 5 per hour per
    network (429 with Retry-After). The answer is always 202 with the same receipt, whether the request
    is new or a duplicate: it never says whether a business or an e-mail is known. Submitting grants
    nothing (no organisation, account, invitation, Trade Address, credential, verified status, credit,
    access or price): a person at Tubebe reviews every request (banks, lenders, insurers, regulators,
    government and trade bodies and auditors in a regulated review) and replies. The server recomputes
    the recommendation the preview showed from the same answers and stores it. Version 1 bodies
    (business_type, areas_served, monthly_orders_band) are still accepted. At most 32 KiB, plain text,
    no uploads, no revenue, no identity documents; the scale measures are self-declared bands. For a J10
    ("Build on Tubebe") recommendation, in the sandbox while partner_journey_enabled is on too, the
    receipt carries a single-use hand-off token (handoff, shown once; Cache-Control no-store) that the
    website puts in the URL fragment of its "Continue on the developer portal" link. While
    network_join_enabled is off this operation answers 404 exactly as an unknown path (text, not a
    problem), before any authentication or database call.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (NetworkRequestCreate): Version 2 sends stakeholder_roles (then contact_title is
            required); a version 1 body (business_type, areas_served, monthly_orders_band) is still
            accepted. The profile fields are NetworkProfile's.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkRequestReceipt
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
