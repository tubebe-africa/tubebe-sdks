# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.consumer_verification import ConsumerVerification
from ...models.consumer_verification_request import ConsumerVerificationRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ConsumerVerificationRequest,
    accept_language: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(accept_language, Unset):
        headers["Accept-Language"] = accept_language

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/public/verifications",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConsumerVerification | None:
    if response.status_code == 200:
        response_200 = ConsumerVerification.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConsumerVerification]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ConsumerVerificationRequest,
    accept_language: str | Unset = UNSET,
) -> Response[ConsumerVerification]:
    """A consumer's check of a pack's code (no account): what the brand published and the code's state

     Public and unauthenticated. The code is the scanned QR (a GS1 Digital Link or an element string with
    a serial). The answer never says genuine: a copied code reads as issued. Status issued, expired,
    recalled (with the brand's notice; it decides before dispensed), dispensed (a pharmacy dispensed the
    pack: expected if a pharmacy or clinic gave it to the caller; with the outlet's town, and its name
    only if it opted in), not_active, or unknown (not issued through Tubebe, or its brand does not offer
    consumer checks). Each check is recorded for the brand (billed to the brand by channel under its
    Authenticity terms) with a keyed hash of the caller's network, never the address; repeat_warning is
    true once the code was checked from two or more other networks in 30 days. Limited per network (429
    with Retry-After). Off everywhere: 404 as an unknown path. Language: message is in Kiswahili when
    the first tag of Accept-Language is sw (sw, sw-KE, any case), else in English; Content-Language says
    which. Only message changes with the language. The Kiswahili is a draft under review (sandbox).

    Args:
        accept_language (str | Unset):  Example: sw.
        body (ConsumerVerificationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsumerVerification]
    """

    kwargs = _get_kwargs(
        body=body,
        accept_language=accept_language,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ConsumerVerificationRequest,
    accept_language: str | Unset = UNSET,
) -> ConsumerVerification | None:
    """A consumer's check of a pack's code (no account): what the brand published and the code's state

     Public and unauthenticated. The code is the scanned QR (a GS1 Digital Link or an element string with
    a serial). The answer never says genuine: a copied code reads as issued. Status issued, expired,
    recalled (with the brand's notice; it decides before dispensed), dispensed (a pharmacy dispensed the
    pack: expected if a pharmacy or clinic gave it to the caller; with the outlet's town, and its name
    only if it opted in), not_active, or unknown (not issued through Tubebe, or its brand does not offer
    consumer checks). Each check is recorded for the brand (billed to the brand by channel under its
    Authenticity terms) with a keyed hash of the caller's network, never the address; repeat_warning is
    true once the code was checked from two or more other networks in 30 days. Limited per network (429
    with Retry-After). Off everywhere: 404 as an unknown path. Language: message is in Kiswahili when
    the first tag of Accept-Language is sw (sw, sw-KE, any case), else in English; Content-Language says
    which. Only message changes with the language. The Kiswahili is a draft under review (sandbox).

    Args:
        accept_language (str | Unset):  Example: sw.
        body (ConsumerVerificationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsumerVerification
    """

    return sync_detailed(
        client=client,
        body=body,
        accept_language=accept_language,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ConsumerVerificationRequest,
    accept_language: str | Unset = UNSET,
) -> Response[ConsumerVerification]:
    """A consumer's check of a pack's code (no account): what the brand published and the code's state

     Public and unauthenticated. The code is the scanned QR (a GS1 Digital Link or an element string with
    a serial). The answer never says genuine: a copied code reads as issued. Status issued, expired,
    recalled (with the brand's notice; it decides before dispensed), dispensed (a pharmacy dispensed the
    pack: expected if a pharmacy or clinic gave it to the caller; with the outlet's town, and its name
    only if it opted in), not_active, or unknown (not issued through Tubebe, or its brand does not offer
    consumer checks). Each check is recorded for the brand (billed to the brand by channel under its
    Authenticity terms) with a keyed hash of the caller's network, never the address; repeat_warning is
    true once the code was checked from two or more other networks in 30 days. Limited per network (429
    with Retry-After). Off everywhere: 404 as an unknown path. Language: message is in Kiswahili when
    the first tag of Accept-Language is sw (sw, sw-KE, any case), else in English; Content-Language says
    which. Only message changes with the language. The Kiswahili is a draft under review (sandbox).

    Args:
        accept_language (str | Unset):  Example: sw.
        body (ConsumerVerificationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsumerVerification]
    """

    kwargs = _get_kwargs(
        body=body,
        accept_language=accept_language,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ConsumerVerificationRequest,
    accept_language: str | Unset = UNSET,
) -> ConsumerVerification | None:
    """A consumer's check of a pack's code (no account): what the brand published and the code's state

     Public and unauthenticated. The code is the scanned QR (a GS1 Digital Link or an element string with
    a serial). The answer never says genuine: a copied code reads as issued. Status issued, expired,
    recalled (with the brand's notice; it decides before dispensed), dispensed (a pharmacy dispensed the
    pack: expected if a pharmacy or clinic gave it to the caller; with the outlet's town, and its name
    only if it opted in), not_active, or unknown (not issued through Tubebe, or its brand does not offer
    consumer checks). Each check is recorded for the brand (billed to the brand by channel under its
    Authenticity terms) with a keyed hash of the caller's network, never the address; repeat_warning is
    true once the code was checked from two or more other networks in 30 days. Limited per network (429
    with Retry-After). Off everywhere: 404 as an unknown path. Language: message is in Kiswahili when
    the first tag of Accept-Language is sw (sw, sw-KE, any case), else in English; Content-Language says
    which. Only message changes with the language. The Kiswahili is a draft under review (sandbox).

    Args:
        accept_language (str | Unset):  Example: sw.
        body (ConsumerVerificationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsumerVerification
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            accept_language=accept_language,
        )
    ).parsed
