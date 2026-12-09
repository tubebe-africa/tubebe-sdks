# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.aggregation import Aggregation
from ...models.aggregation_create import AggregationCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: AggregationCreate,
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
        "url": "/aggregations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Aggregation | None:
    if response.status_code == 201:
        response_201 = Aggregation.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Aggregation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: AggregationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Aggregation]:
    """Pack serials or SSCCs into an SSCC, or take them out (up to 1,000 per call)

     A child is in one SSCC at a time (409 rule_violated if it is packed already: take it out first); an
    SSCC cannot contain itself at any depth, and nesting stops at 8 SSCC levels. Serials must be
    commissioned serials of yours. SSCCs need a correct GS1 check digit.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (AggregationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Aggregation]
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
    body: AggregationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Aggregation | None:
    """Pack serials or SSCCs into an SSCC, or take them out (up to 1,000 per call)

     A child is in one SSCC at a time (409 rule_violated if it is packed already: take it out first); an
    SSCC cannot contain itself at any depth, and nesting stops at 8 SSCC levels. Serials must be
    commissioned serials of yours. SSCCs need a correct GS1 check digit.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (AggregationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Aggregation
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
    body: AggregationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Aggregation]:
    """Pack serials or SSCCs into an SSCC, or take them out (up to 1,000 per call)

     A child is in one SSCC at a time (409 rule_violated if it is packed already: take it out first); an
    SSCC cannot contain itself at any depth, and nesting stops at 8 SSCC levels. Serials must be
    commissioned serials of yours. SSCCs need a correct GS1 check digit.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (AggregationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Aggregation]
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
    body: AggregationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Aggregation | None:
    """Pack serials or SSCCs into an SSCC, or take them out (up to 1,000 per call)

     A child is in one SSCC at a time (409 rule_violated if it is packed already: take it out first); an
    SSCC cannot contain itself at any depth, and nesting stops at 8 SSCC levels. Serials must be
    commissioned serials of yours. SSCCs need a correct GS1 check digit.

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (AggregationCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Aggregation
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
