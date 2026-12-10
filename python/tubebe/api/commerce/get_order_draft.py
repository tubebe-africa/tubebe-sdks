# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.order_draft import OrderDraft
from ...types import UNSET, Response, Unset


def _get_kwargs(
    order_draft_id: str,
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/order-drafts/{order_draft_id}".format(
            order_draft_id=quote(str(order_draft_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> OrderDraft | None:
    if response.status_code == 200:
        response_200 = OrderDraft.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[OrderDraft]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    order_draft_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[OrderDraft]:
    """A saved order draft

     An open draft that has passed `expires_at` is reported as `expired`. While order_drafts is off for
    your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        order_draft_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrderDraft]
    """

    kwargs = _get_kwargs(
        order_draft_id=order_draft_id,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    order_draft_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> OrderDraft | None:
    """A saved order draft

     An open draft that has passed `expires_at` is reported as `expired`. While order_drafts is off for
    your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        order_draft_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrderDraft
    """

    return sync_detailed(
        order_draft_id=order_draft_id,
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    order_draft_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[OrderDraft]:
    """A saved order draft

     An open draft that has passed `expires_at` is reported as `expired`. While order_drafts is off for
    your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        order_draft_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrderDraft]
    """

    kwargs = _get_kwargs(
        order_draft_id=order_draft_id,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    order_draft_id: str,
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> OrderDraft | None:
    """A saved order draft

     An open draft that has passed `expires_at` is reported as `expired`. While order_drafts is off for
    your organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        order_draft_id (str):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrderDraft
    """

    return (
        await asyncio_detailed(
            order_draft_id=order_draft_id,
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
