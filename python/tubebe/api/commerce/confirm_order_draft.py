# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.order import Order
from ...models.order_draft_confirm import OrderDraftConfirm
from ...types import UNSET, Response, Unset


def _get_kwargs(
    order_draft_id: str,
    *,
    body: OrderDraftConfirm,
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
        "url": "/order-drafts/{order_draft_id}/confirm".format(
            order_draft_id=quote(str(order_draft_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Order | None:
    if response.status_code == 200:
        response_200 = Order.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = Order.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Order]:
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
    body: OrderDraftConfirm,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Order]:
    """Place a draft as an order (emits order.created)

     Places the order the draft describes, by the same rules as POST /orders: the order is priced from
    the offers in force now, the supplier's trading terms apply, and it is created with status
    `submitted`. The draft goes to state `committed` with `order_id`, in the same transaction. Send
    `version`, the version you read. One draft places one order. Confirming a draft that is already
    committed answers 200 with the order it placed, however long ago and whatever Idempotency-Key the
    call carries; two confirms at the same time place one order, and the second answers with it. Every
    refusal of POST /orders is answered unchanged and leaves the draft open: for example 409
    ordering_paused; 422 lines at_least_1 (a draft without lines), below_minimum_order_value, a line's
    product_id not_found, product_discontinued or not_offered_to_you, a line's offer_id
    offer_not_valid_today. `expected_total` is optional: the total you showed the person. When the order
    would come to another total, nothing is placed and the answer is 409 draft_changed, whose `errors`
    give today's total (expected_total: total_differs, or no_total when a line has no price) and each
    line's price today (lines[n]: price_today or no_price). A draft stores no price, so the answer
    cannot say what a price was. Without `expected_total` the order is placed at today's prices, as POST
    /orders does. 409 draft_changed also when `version` is not the draft's current version; 409
    invalid_state when the draft is discarded or expired; 422 expected_total.currency
    must_match_draft_currency. While order_drafts is off for your organisation (sandbox on, production
    off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        order_draft_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderDraftConfirm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Order]
    """

    kwargs = _get_kwargs(
        order_draft_id=order_draft_id,
        body=body,
        idempotency_key=idempotency_key,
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
    body: OrderDraftConfirm,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Order | None:
    """Place a draft as an order (emits order.created)

     Places the order the draft describes, by the same rules as POST /orders: the order is priced from
    the offers in force now, the supplier's trading terms apply, and it is created with status
    `submitted`. The draft goes to state `committed` with `order_id`, in the same transaction. Send
    `version`, the version you read. One draft places one order. Confirming a draft that is already
    committed answers 200 with the order it placed, however long ago and whatever Idempotency-Key the
    call carries; two confirms at the same time place one order, and the second answers with it. Every
    refusal of POST /orders is answered unchanged and leaves the draft open: for example 409
    ordering_paused; 422 lines at_least_1 (a draft without lines), below_minimum_order_value, a line's
    product_id not_found, product_discontinued or not_offered_to_you, a line's offer_id
    offer_not_valid_today. `expected_total` is optional: the total you showed the person. When the order
    would come to another total, nothing is placed and the answer is 409 draft_changed, whose `errors`
    give today's total (expected_total: total_differs, or no_total when a line has no price) and each
    line's price today (lines[n]: price_today or no_price). A draft stores no price, so the answer
    cannot say what a price was. Without `expected_total` the order is placed at today's prices, as POST
    /orders does. 409 draft_changed also when `version` is not the draft's current version; 409
    invalid_state when the draft is discarded or expired; 422 expected_total.currency
    must_match_draft_currency. While order_drafts is off for your organisation (sandbox on, production
    off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        order_draft_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderDraftConfirm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Order
    """

    return sync_detailed(
        order_draft_id=order_draft_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    order_draft_id: str,
    *,
    client: AuthenticatedClient,
    body: OrderDraftConfirm,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Order]:
    """Place a draft as an order (emits order.created)

     Places the order the draft describes, by the same rules as POST /orders: the order is priced from
    the offers in force now, the supplier's trading terms apply, and it is created with status
    `submitted`. The draft goes to state `committed` with `order_id`, in the same transaction. Send
    `version`, the version you read. One draft places one order. Confirming a draft that is already
    committed answers 200 with the order it placed, however long ago and whatever Idempotency-Key the
    call carries; two confirms at the same time place one order, and the second answers with it. Every
    refusal of POST /orders is answered unchanged and leaves the draft open: for example 409
    ordering_paused; 422 lines at_least_1 (a draft without lines), below_minimum_order_value, a line's
    product_id not_found, product_discontinued or not_offered_to_you, a line's offer_id
    offer_not_valid_today. `expected_total` is optional: the total you showed the person. When the order
    would come to another total, nothing is placed and the answer is 409 draft_changed, whose `errors`
    give today's total (expected_total: total_differs, or no_total when a line has no price) and each
    line's price today (lines[n]: price_today or no_price). A draft stores no price, so the answer
    cannot say what a price was. Without `expected_total` the order is placed at today's prices, as POST
    /orders does. 409 draft_changed also when `version` is not the draft's current version; 409
    invalid_state when the draft is discarded or expired; 422 expected_total.currency
    must_match_draft_currency. While order_drafts is off for your organisation (sandbox on, production
    off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        order_draft_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderDraftConfirm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Order]
    """

    kwargs = _get_kwargs(
        order_draft_id=order_draft_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    order_draft_id: str,
    *,
    client: AuthenticatedClient,
    body: OrderDraftConfirm,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Order | None:
    """Place a draft as an order (emits order.created)

     Places the order the draft describes, by the same rules as POST /orders: the order is priced from
    the offers in force now, the supplier's trading terms apply, and it is created with status
    `submitted`. The draft goes to state `committed` with `order_id`, in the same transaction. Send
    `version`, the version you read. One draft places one order. Confirming a draft that is already
    committed answers 200 with the order it placed, however long ago and whatever Idempotency-Key the
    call carries; two confirms at the same time place one order, and the second answers with it. Every
    refusal of POST /orders is answered unchanged and leaves the draft open: for example 409
    ordering_paused; 422 lines at_least_1 (a draft without lines), below_minimum_order_value, a line's
    product_id not_found, product_discontinued or not_offered_to_you, a line's offer_id
    offer_not_valid_today. `expected_total` is optional: the total you showed the person. When the order
    would come to another total, nothing is placed and the answer is 409 draft_changed, whose `errors`
    give today's total (expected_total: total_differs, or no_total when a line has no price) and each
    line's price today (lines[n]: price_today or no_price). A draft stores no price, so the answer
    cannot say what a price was. Without `expected_total` the order is placed at today's prices, as POST
    /orders does. 409 draft_changed also when `version` is not the draft's current version; 409
    invalid_state when the draft is discarded or expired; 422 expected_total.currency
    must_match_draft_currency. While order_drafts is off for your organisation (sandbox on, production
    off) this operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        order_draft_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderDraftConfirm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Order
    """

    return (
        await asyncio_detailed(
            order_draft_id=order_draft_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
