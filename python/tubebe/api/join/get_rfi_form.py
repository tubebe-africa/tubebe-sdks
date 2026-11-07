# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.rfi_form import RfiForm
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/rfi",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RfiForm | None:
    if response.status_code == 200:
        response_200 = RfiForm.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RfiForm]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[RfiForm]:
    """Open a request for information: its questions, saved answers and prefill (the link token, no
    account)

     For the person Tubebe e-mailed a request for information (RFI) after reviewing their "Join the
    network" request. Authenticated by the link's single-use token in the header `Authorization: RFI
    <token>` (43 characters), never in the URL. Returns the questions for the organisation's roles (no
    prices), the answers saved so far with their revision, what is still missing to submit, and a
    prefill from the Join request (the organisation, and the Step 3 measures it declared, by RFI field).
    The first read marks the RFI opened; opening does not use the link up. After submission the form is
    read-only (editable false) for 90 days. 401 rfi_token_required without a token; 404 for an unknown
    token; 410 rfi_link_gone when the link was revoked, replaced by a new one, passed its 14-day
    deadline before submission, or its request was closed or erased. Limited per link and per network
    (429 with Retry-After). While rfi_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RfiForm]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> RfiForm | None:
    """Open a request for information: its questions, saved answers and prefill (the link token, no
    account)

     For the person Tubebe e-mailed a request for information (RFI) after reviewing their "Join the
    network" request. Authenticated by the link's single-use token in the header `Authorization: RFI
    <token>` (43 characters), never in the URL. Returns the questions for the organisation's roles (no
    prices), the answers saved so far with their revision, what is still missing to submit, and a
    prefill from the Join request (the organisation, and the Step 3 measures it declared, by RFI field).
    The first read marks the RFI opened; opening does not use the link up. After submission the form is
    read-only (editable false) for 90 days. 401 rfi_token_required without a token; 404 for an unknown
    token; 410 rfi_link_gone when the link was revoked, replaced by a new one, passed its 14-day
    deadline before submission, or its request was closed or erased. Limited per link and per network
    (429 with Retry-After). While rfi_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RfiForm
    """

    return sync_detailed(
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[RfiForm]:
    """Open a request for information: its questions, saved answers and prefill (the link token, no
    account)

     For the person Tubebe e-mailed a request for information (RFI) after reviewing their "Join the
    network" request. Authenticated by the link's single-use token in the header `Authorization: RFI
    <token>` (43 characters), never in the URL. Returns the questions for the organisation's roles (no
    prices), the answers saved so far with their revision, what is still missing to submit, and a
    prefill from the Join request (the organisation, and the Step 3 measures it declared, by RFI field).
    The first read marks the RFI opened; opening does not use the link up. After submission the form is
    read-only (editable false) for 90 days. 401 rfi_token_required without a token; 404 for an unknown
    token; 410 rfi_link_gone when the link was revoked, replaced by a new one, passed its 14-day
    deadline before submission, or its request was closed or erased. Limited per link and per network
    (429 with Retry-After). While rfi_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RfiForm]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> RfiForm | None:
    """Open a request for information: its questions, saved answers and prefill (the link token, no
    account)

     For the person Tubebe e-mailed a request for information (RFI) after reviewing their "Join the
    network" request. Authenticated by the link's single-use token in the header `Authorization: RFI
    <token>` (43 characters), never in the URL. Returns the questions for the organisation's roles (no
    prices), the answers saved so far with their revision, what is still missing to submit, and a
    prefill from the Join request (the organisation, and the Step 3 measures it declared, by RFI field).
    The first read marks the RFI opened; opening does not use the link up. After submission the form is
    read-only (editable false) for 90 days. 401 rfi_token_required without a token; 404 for an unknown
    token; 410 rfi_link_gone when the link was revoked, replaced by a new one, passed its 14-day
    deadline before submission, or its request was closed or erased. Limited per link and per network
    (429 with Retry-After). While rfi_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RfiForm
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
