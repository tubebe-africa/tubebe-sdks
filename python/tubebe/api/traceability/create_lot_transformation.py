# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.lot_transformation import LotTransformation
from ...models.lot_transformation_create import LotTransformationCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: LotTransformationCreate,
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
        "url": "/lot-transformations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> LotTransformation | None:
    if response.status_code == 201:
        response_201 = LotTransformation.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[LotTransformation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: LotTransformationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[LotTransformation]:
    """Record a split, merge, repack, grade or process at the pack house; creates the output lots (emits
    lot_transformation.recorded)

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (LotTransformationCreate): split: one input, two or more outputs; merge: two or more
            inputs, one output. Inputs are your lots (never more than a lot holds in total); outputs
            are new lots, created here (kind packed by default), inheriting the inputs' origin when
            they share one. Append-only: correct a mistake with another transformation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LotTransformation]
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
    body: LotTransformationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> LotTransformation | None:
    """Record a split, merge, repack, grade or process at the pack house; creates the output lots (emits
    lot_transformation.recorded)

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (LotTransformationCreate): split: one input, two or more outputs; merge: two or more
            inputs, one output. Inputs are your lots (never more than a lot holds in total); outputs
            are new lots, created here (kind packed by default), inheriting the inputs' origin when
            they share one. Append-only: correct a mistake with another transformation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LotTransformation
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
    body: LotTransformationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[LotTransformation]:
    """Record a split, merge, repack, grade or process at the pack house; creates the output lots (emits
    lot_transformation.recorded)

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (LotTransformationCreate): split: one input, two or more outputs; merge: two or more
            inputs, one output. Inputs are your lots (never more than a lot holds in total); outputs
            are new lots, created here (kind packed by default), inheriting the inputs' origin when
            they share one. Append-only: correct a mistake with another transformation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LotTransformation]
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
    body: LotTransformationCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> LotTransformation | None:
    """Record a split, merge, repack, grade or process at the pack house; creates the output lots (emits
    lot_transformation.recorded)

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (LotTransformationCreate): split: one input, two or more outputs; merge: two or more
            inputs, one output. Inputs are your lots (never more than a lot holds in total); outputs
            are new lots, created here (kind packed by default), inheriting the inputs' origin when
            they share one. Append-only: correct a mistake with another transformation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LotTransformation
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
