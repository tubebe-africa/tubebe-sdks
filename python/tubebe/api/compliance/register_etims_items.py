# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.etims_item_registration_request import EtimsItemRegistrationRequest
from ...models.etims_item_registration_result import EtimsItemRegistrationResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: EtimsItemRegistrationRequest,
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
        "url": "/e-invoicing/items/register",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EtimsItemRegistrationResult | None:
    if response.status_code == 200:
        response_200 = EtimsItemRegistrationResult.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EtimsItemRegistrationResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: EtimsItemRegistrationRequest,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EtimsItemRegistrationResult]:
    """Register your products with eTIMS (KRA's sandbox; one action, no second approval)

     Sends KRA's /saveItem for each product (up to 20), through your issuing OSCU solution: to KRA's
    sandbox for a sandbox solution, to Tubebe's simulated KRA for a simulated one. The item code is
    recorded on the product only after KRA answered 000. Each product is answered: registered, existing
    (it already had a code: never changed), refused (KRA's code; nothing recorded), unknown or not_sent
    (the run stopped there; register it again: the same code is sent). Your own tax record, so one
    action: there is no second approval. Every product must carry KRA's item class, a known item type
    and a tax class A to E (422 with the product's index otherwise; nothing is sent). Sandbox only: 403
    etims_items_sandbox_only in production; 409 etims_registration_required,
    etims_oscu_solution_required or etims_control_unit_not_ready when your eTIMS set-up is not ready;
    403 etims_not_enabled while eTIMS is off for you.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (EtimsItemRegistrationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EtimsItemRegistrationResult]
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
    body: EtimsItemRegistrationRequest,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EtimsItemRegistrationResult | None:
    """Register your products with eTIMS (KRA's sandbox; one action, no second approval)

     Sends KRA's /saveItem for each product (up to 20), through your issuing OSCU solution: to KRA's
    sandbox for a sandbox solution, to Tubebe's simulated KRA for a simulated one. The item code is
    recorded on the product only after KRA answered 000. Each product is answered: registered, existing
    (it already had a code: never changed), refused (KRA's code; nothing recorded), unknown or not_sent
    (the run stopped there; register it again: the same code is sent). Your own tax record, so one
    action: there is no second approval. Every product must carry KRA's item class, a known item type
    and a tax class A to E (422 with the product's index otherwise; nothing is sent). Sandbox only: 403
    etims_items_sandbox_only in production; 409 etims_registration_required,
    etims_oscu_solution_required or etims_control_unit_not_ready when your eTIMS set-up is not ready;
    403 etims_not_enabled while eTIMS is off for you.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (EtimsItemRegistrationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EtimsItemRegistrationResult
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
    body: EtimsItemRegistrationRequest,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EtimsItemRegistrationResult]:
    """Register your products with eTIMS (KRA's sandbox; one action, no second approval)

     Sends KRA's /saveItem for each product (up to 20), through your issuing OSCU solution: to KRA's
    sandbox for a sandbox solution, to Tubebe's simulated KRA for a simulated one. The item code is
    recorded on the product only after KRA answered 000. Each product is answered: registered, existing
    (it already had a code: never changed), refused (KRA's code; nothing recorded), unknown or not_sent
    (the run stopped there; register it again: the same code is sent). Your own tax record, so one
    action: there is no second approval. Every product must carry KRA's item class, a known item type
    and a tax class A to E (422 with the product's index otherwise; nothing is sent). Sandbox only: 403
    etims_items_sandbox_only in production; 409 etims_registration_required,
    etims_oscu_solution_required or etims_control_unit_not_ready when your eTIMS set-up is not ready;
    403 etims_not_enabled while eTIMS is off for you.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (EtimsItemRegistrationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EtimsItemRegistrationResult]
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
    body: EtimsItemRegistrationRequest,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EtimsItemRegistrationResult | None:
    """Register your products with eTIMS (KRA's sandbox; one action, no second approval)

     Sends KRA's /saveItem for each product (up to 20), through your issuing OSCU solution: to KRA's
    sandbox for a sandbox solution, to Tubebe's simulated KRA for a simulated one. The item code is
    recorded on the product only after KRA answered 000. Each product is answered: registered, existing
    (it already had a code: never changed), refused (KRA's code; nothing recorded), unknown or not_sent
    (the run stopped there; register it again: the same code is sent). Your own tax record, so one
    action: there is no second approval. Every product must carry KRA's item class, a known item type
    and a tax class A to E (422 with the product's index otherwise; nothing is sent). Sandbox only: 403
    etims_items_sandbox_only in production; 409 etims_registration_required,
    etims_oscu_solution_required or etims_control_unit_not_ready when your eTIMS set-up is not ready;
    403 etims_not_enabled while eTIMS is off for you.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (EtimsItemRegistrationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EtimsItemRegistrationResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
