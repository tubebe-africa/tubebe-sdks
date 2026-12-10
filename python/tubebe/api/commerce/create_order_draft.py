# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.order_draft import OrderDraft
from ...models.order_draft_create import OrderDraftCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: OrderDraftCreate,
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
        "url": "/order-drafts",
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

    if response.status_code == 201:
        response_201 = OrderDraft.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient,
    body: OrderDraftCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[OrderDraft]:
    """Save an order you have not placed yet

     Saves a draft for one supplier and one outlet of yours. Nothing is ordered, priced, reserved or
    charged, the supplier is told nothing and no event is emitted: an order exists only once the draft
    is confirmed. `lines` may be empty. Whether a product can still be ordered is checked when the draft
    is confirmed, not here. There is one open draft for a supplier and outlet (a draft without an outlet
    counts as one outlet). When one already exists, this operation answers 200 with THAT draft,
    unchanged: the lines in this request are not saved. Change it with PATCH. A new draft answers 201.
    At most 20 open drafts for an outlet: 409 order_draft_limit_reached. A draft expires 14 days after
    its last change. 422: supplier_id cannot_be_yourself or not_found; ship_to_location_id
    must_be_your_location; lines at_most_500; a line's line_id duplicate; a line's batch or expiry_date
    unknown_field (a draft line has neither). While order_drafts is off for your organisation (sandbox
    on, production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderDraftCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrderDraft]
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
    body: OrderDraftCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> OrderDraft | None:
    """Save an order you have not placed yet

     Saves a draft for one supplier and one outlet of yours. Nothing is ordered, priced, reserved or
    charged, the supplier is told nothing and no event is emitted: an order exists only once the draft
    is confirmed. `lines` may be empty. Whether a product can still be ordered is checked when the draft
    is confirmed, not here. There is one open draft for a supplier and outlet (a draft without an outlet
    counts as one outlet). When one already exists, this operation answers 200 with THAT draft,
    unchanged: the lines in this request are not saved. Change it with PATCH. A new draft answers 201.
    At most 20 open drafts for an outlet: 409 order_draft_limit_reached. A draft expires 14 days after
    its last change. 422: supplier_id cannot_be_yourself or not_found; ship_to_location_id
    must_be_your_location; lines at_most_500; a line's line_id duplicate; a line's batch or expiry_date
    unknown_field (a draft line has neither). While order_drafts is off for your organisation (sandbox
    on, production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderDraftCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrderDraft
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
    body: OrderDraftCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[OrderDraft]:
    """Save an order you have not placed yet

     Saves a draft for one supplier and one outlet of yours. Nothing is ordered, priced, reserved or
    charged, the supplier is told nothing and no event is emitted: an order exists only once the draft
    is confirmed. `lines` may be empty. Whether a product can still be ordered is checked when the draft
    is confirmed, not here. There is one open draft for a supplier and outlet (a draft without an outlet
    counts as one outlet). When one already exists, this operation answers 200 with THAT draft,
    unchanged: the lines in this request are not saved. Change it with PATCH. A new draft answers 201.
    At most 20 open drafts for an outlet: 409 order_draft_limit_reached. A draft expires 14 days after
    its last change. 422: supplier_id cannot_be_yourself or not_found; ship_to_location_id
    must_be_your_location; lines at_most_500; a line's line_id duplicate; a line's batch or expiry_date
    unknown_field (a draft line has neither). While order_drafts is off for your organisation (sandbox
    on, production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderDraftCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrderDraft]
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
    body: OrderDraftCreate,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> OrderDraft | None:
    """Save an order you have not placed yet

     Saves a draft for one supplier and one outlet of yours. Nothing is ordered, priced, reserved or
    charged, the supplier is told nothing and no event is emitted: an order exists only once the draft
    is confirmed. `lines` may be empty. Whether a product can still be ordered is checked when the draft
    is confirmed, not here. There is one open draft for a supplier and outlet (a draft without an outlet
    counts as one outlet). When one already exists, this operation answers 200 with THAT draft,
    unchanged: the lines in this request are not saved. Change it with PATCH. A new draft answers 201.
    At most 20 open drafts for an outlet: 409 order_draft_limit_reached. A draft expires 14 days after
    its last change. 422: supplier_id cannot_be_yourself or not_found; ship_to_location_id
    must_be_your_location; lines at_most_500; a line's line_id duplicate; a line's batch or expiry_date
    unknown_field (a draft line has neither). While order_drafts is off for your organisation (sandbox
    on, production off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderDraftCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrderDraft
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
