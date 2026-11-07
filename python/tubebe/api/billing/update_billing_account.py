# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.billing_account import BillingAccount
from ...models.billing_account_update import BillingAccountUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: BillingAccountUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/billing/account",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BillingAccount | None:
    if response.status_code == 200:
        response_200 = BillingAccount.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BillingAccount]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BillingAccountUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[BillingAccount]:
    """Change your order of funding methods, your threshold or your billing contacts (a new version; emits
    billing_account.updated)

     Each new charge is funded by the first method in your order that is eligible at its milestone, so a
    change applies to new chargeable work only; charges already rated keep the method and rate they
    locked (ADR-REV-02). A method you may not choose is refused (422 funding_method_unavailable: prepaid
    credits while prepaid_credits_enabled is off, DS-017; netted fees only under controlled collection,
    and never as the last method, netted_needs_a_fallback; postpaid and threshold only under Tubebe's
    credit terms, ADR-REV-05). The threshold is at most the credit limit. Billing contacts are
    references to contacts on file, never copies. Errors: 403 mode_disabled while
    billing_accounts_enabled is off (production: off). 412 precondition_failed, 422 validation_failed.

    Args:
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (BillingAccountUpdate): Any of the three; at least one. A field you leave out keeps
            its value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BillingAccount]
    """

    kwargs = _get_kwargs(
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: BillingAccountUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> BillingAccount | None:
    """Change your order of funding methods, your threshold or your billing contacts (a new version; emits
    billing_account.updated)

     Each new charge is funded by the first method in your order that is eligible at its milestone, so a
    change applies to new chargeable work only; charges already rated keep the method and rate they
    locked (ADR-REV-02). A method you may not choose is refused (422 funding_method_unavailable: prepaid
    credits while prepaid_credits_enabled is off, DS-017; netted fees only under controlled collection,
    and never as the last method, netted_needs_a_fallback; postpaid and threshold only under Tubebe's
    credit terms, ADR-REV-05). The threshold is at most the credit limit. Billing contacts are
    references to contacts on file, never copies. Errors: 403 mode_disabled while
    billing_accounts_enabled is off (production: off). 412 precondition_failed, 422 validation_failed.

    Args:
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (BillingAccountUpdate): Any of the three; at least one. A field you leave out keeps
            its value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BillingAccount
    """

    return sync_detailed(
        client=client,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BillingAccountUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[BillingAccount]:
    """Change your order of funding methods, your threshold or your billing contacts (a new version; emits
    billing_account.updated)

     Each new charge is funded by the first method in your order that is eligible at its milestone, so a
    change applies to new chargeable work only; charges already rated keep the method and rate they
    locked (ADR-REV-02). A method you may not choose is refused (422 funding_method_unavailable: prepaid
    credits while prepaid_credits_enabled is off, DS-017; netted fees only under controlled collection,
    and never as the last method, netted_needs_a_fallback; postpaid and threshold only under Tubebe's
    credit terms, ADR-REV-05). The threshold is at most the credit limit. Billing contacts are
    references to contacts on file, never copies. Errors: 403 mode_disabled while
    billing_accounts_enabled is off (production: off). 412 precondition_failed, 422 validation_failed.

    Args:
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (BillingAccountUpdate): Any of the three; at least one. A field you leave out keeps
            its value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BillingAccount]
    """

    kwargs = _get_kwargs(
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: BillingAccountUpdate,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> BillingAccount | None:
    """Change your order of funding methods, your threshold or your billing contacts (a new version; emits
    billing_account.updated)

     Each new charge is funded by the first method in your order that is eligible at its milestone, so a
    change applies to new chargeable work only; charges already rated keep the method and rate they
    locked (ADR-REV-02). A method you may not choose is refused (422 funding_method_unavailable: prepaid
    credits while prepaid_credits_enabled is off, DS-017; netted fees only under controlled collection,
    and never as the last method, netted_needs_a_fallback; postpaid and threshold only under Tubebe's
    credit terms, ADR-REV-05). The threshold is at most the credit limit. Billing contacts are
    references to contacts on file, never copies. Errors: 403 mode_disabled while
    billing_accounts_enabled is off (production: off). 412 precondition_failed, 422 validation_failed.

    Args:
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (BillingAccountUpdate): Any of the three; at least one. A field you leave out keeps
            its value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BillingAccount
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
