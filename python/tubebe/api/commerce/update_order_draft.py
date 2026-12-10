# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.order_draft import OrderDraft
from ...models.order_draft_update import OrderDraftUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    order_draft_id: str,
    *,
    body: OrderDraftUpdate,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/order-drafts/{order_draft_id}".format(
            order_draft_id=quote(str(order_draft_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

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
    body: OrderDraftUpdate,
    tubebe_version: str | Unset = UNSET,
) -> Response[OrderDraft]:
    """Change an open draft's lines, outlet or delivery date

     Send `version`, the version you read, and what changes: `lines` replaces every line;
    `ship_to_location_id` and `requested_delivery_date` take a value, or null to clear them; a field
    left out stays as it is. The supplier and the currency of a draft never change: start another draft.
    Every change raises `version`, sets `updated_by` and moves `expires_at` to 14 days from now. 409
    draft_changed when `version` is not the draft's current version (someone else changed it: read it
    again); 409 invalid_state when the draft is not open; 409 order_draft_exists when the new outlet
    already has an open draft for this supplier; 409 order_draft_limit_reached when the new outlet
    already has 20 open drafts. 422 as for saving a draft. While order_drafts is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        order_draft_id (str):
        tubebe_version (str | Unset):
        body (OrderDraftUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrderDraft]
    """

    kwargs = _get_kwargs(
        order_draft_id=order_draft_id,
        body=body,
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
    body: OrderDraftUpdate,
    tubebe_version: str | Unset = UNSET,
) -> OrderDraft | None:
    """Change an open draft's lines, outlet or delivery date

     Send `version`, the version you read, and what changes: `lines` replaces every line;
    `ship_to_location_id` and `requested_delivery_date` take a value, or null to clear them; a field
    left out stays as it is. The supplier and the currency of a draft never change: start another draft.
    Every change raises `version`, sets `updated_by` and moves `expires_at` to 14 days from now. 409
    draft_changed when `version` is not the draft's current version (someone else changed it: read it
    again); 409 invalid_state when the draft is not open; 409 order_draft_exists when the new outlet
    already has an open draft for this supplier; 409 order_draft_limit_reached when the new outlet
    already has 20 open drafts. 422 as for saving a draft. While order_drafts is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        order_draft_id (str):
        tubebe_version (str | Unset):
        body (OrderDraftUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrderDraft
    """

    return sync_detailed(
        order_draft_id=order_draft_id,
        client=client,
        body=body,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    order_draft_id: str,
    *,
    client: AuthenticatedClient,
    body: OrderDraftUpdate,
    tubebe_version: str | Unset = UNSET,
) -> Response[OrderDraft]:
    """Change an open draft's lines, outlet or delivery date

     Send `version`, the version you read, and what changes: `lines` replaces every line;
    `ship_to_location_id` and `requested_delivery_date` take a value, or null to clear them; a field
    left out stays as it is. The supplier and the currency of a draft never change: start another draft.
    Every change raises `version`, sets `updated_by` and moves `expires_at` to 14 days from now. 409
    draft_changed when `version` is not the draft's current version (someone else changed it: read it
    again); 409 invalid_state when the draft is not open; 409 order_draft_exists when the new outlet
    already has an open draft for this supplier; 409 order_draft_limit_reached when the new outlet
    already has 20 open drafts. 422 as for saving a draft. While order_drafts is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        order_draft_id (str):
        tubebe_version (str | Unset):
        body (OrderDraftUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrderDraft]
    """

    kwargs = _get_kwargs(
        order_draft_id=order_draft_id,
        body=body,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    order_draft_id: str,
    *,
    client: AuthenticatedClient,
    body: OrderDraftUpdate,
    tubebe_version: str | Unset = UNSET,
) -> OrderDraft | None:
    """Change an open draft's lines, outlet or delivery date

     Send `version`, the version you read, and what changes: `lines` replaces every line;
    `ship_to_location_id` and `requested_delivery_date` take a value, or null to clear them; a field
    left out stays as it is. The supplier and the currency of a draft never change: start another draft.
    Every change raises `version`, sets `updated_by` and moves `expires_at` to 14 days from now. 409
    draft_changed when `version` is not the draft's current version (someone else changed it: read it
    again); 409 invalid_state when the draft is not open; 409 order_draft_exists when the new outlet
    already has an open draft for this supplier; 409 order_draft_limit_reached when the new outlet
    already has 20 open drafts. 422 as for saving a draft. While order_drafts is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        order_draft_id (str):
        tubebe_version (str | Unset):
        body (OrderDraftUpdate):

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
            body=body,
            tubebe_version=tubebe_version,
        )
    ).parsed
