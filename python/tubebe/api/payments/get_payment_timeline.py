# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.payment_timeline import PaymentTimeline
from ...types import UNSET, Response, Unset


def _get_kwargs(
    payment_id: str,
    *,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/payments/{payment_id}/timeline".format(
            payment_id=quote(str(payment_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PaymentTimeline | None:
    if response.status_code == 200:
        response_200 = PaymentTimeline.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PaymentTimeline]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    payment_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentTimeline]:
    """Everything that happened to a payment, in order, with the evidence tier at each step

     The same facts as the payment's events, with the tier, the label (English and Kiswahili) and the
    server-generated correlation ID of each step. Provider raw payloads are never shown. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 404 not_found.

    Args:
        payment_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentTimeline]
    """

    kwargs = _get_kwargs(
        payment_id=payment_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    payment_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentTimeline | None:
    """Everything that happened to a payment, in order, with the evidence tier at each step

     The same facts as the payment's events, with the tier, the label (English and Kiswahili) and the
    server-generated correlation ID of each step. Provider raw payloads are never shown. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 404 not_found.

    Args:
        payment_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentTimeline
    """

    return sync_detailed(
        payment_id=payment_id,
        client=client,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    payment_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[PaymentTimeline]:
    """Everything that happened to a payment, in order, with the evidence tier at each step

     The same facts as the payment's events, with the tier, the label (English and Kiswahili) and the
    server-generated correlation ID of each step. Provider raw payloads are never shown. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 404 not_found.

    Args:
        payment_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaymentTimeline]
    """

    kwargs = _get_kwargs(
        payment_id=payment_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    payment_id: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> PaymentTimeline | None:
    """Everything that happened to a payment, in order, with the evidence tier at each step

     The same facts as the payment's events, with the tier, the label (English and Kiswahili) and the
    server-generated correlation ID of each step. Provider raw payloads are never shown. Errors: 403
    mode_disabled while payments_core_enabled is off (production: off). 404 not_found.

    Args:
        payment_id (str):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaymentTimeline
    """

    return (
        await asyncio_detailed(
            payment_id=payment_id,
            client=client,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
