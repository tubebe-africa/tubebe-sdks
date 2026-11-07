# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.order import Order
from ...models.order_cancel import OrderCancel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    order_id: str,
    *,
    body: OrderCancel | Unset = UNSET,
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
        "url": "/orders/{order_id}/cancel".format(
            order_id=quote(str(order_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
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
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: OrderCancel | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Order]:
    """Buyer or supplier cancels an order before it is fulfilled (emits order.cancelled)

     Either party, while the order is submitted, accepted or partially fulfilled. Refused with 409
    shipment_in_flight while a shipment of the order is booked, dispatched, in transit or in exception
    (DS-283): record the delivery of goods on the road first (its ePOD is always accepted), and have a
    booked shipment cancelled by its shipper. What was still outstanding on each line becomes its
    cancelled_quantity.

    Deprecated for a partly delivered order (DS-281): use POST /orders/{order_id}/close-remainder, which
    keeps the delivered part (status closed). Until the sunset, 2027-10-25T00:00:00Z (12 months'
    notice), cancelling a partially_fulfilled order still works and the answer carries Deprecation and
    Sunset; the delivered goods stay a completed trade at their delivered value. From the sunset it is
    refused with 409 use_close_remainder. SDKs: branch on the code; nothing changes for submitted or
    accepted orders.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderCancel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Order]
    """

    kwargs = _get_kwargs(
        order_id=order_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: OrderCancel | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Order | None:
    """Buyer or supplier cancels an order before it is fulfilled (emits order.cancelled)

     Either party, while the order is submitted, accepted or partially fulfilled. Refused with 409
    shipment_in_flight while a shipment of the order is booked, dispatched, in transit or in exception
    (DS-283): record the delivery of goods on the road first (its ePOD is always accepted), and have a
    booked shipment cancelled by its shipper. What was still outstanding on each line becomes its
    cancelled_quantity.

    Deprecated for a partly delivered order (DS-281): use POST /orders/{order_id}/close-remainder, which
    keeps the delivered part (status closed). Until the sunset, 2027-10-25T00:00:00Z (12 months'
    notice), cancelling a partially_fulfilled order still works and the answer carries Deprecation and
    Sunset; the delivered goods stay a completed trade at their delivered value. From the sunset it is
    refused with 409 use_close_remainder. SDKs: branch on the code; nothing changes for submitted or
    accepted orders.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderCancel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Order
    """

    return sync_detailed(
        order_id=order_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: OrderCancel | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Order]:
    """Buyer or supplier cancels an order before it is fulfilled (emits order.cancelled)

     Either party, while the order is submitted, accepted or partially fulfilled. Refused with 409
    shipment_in_flight while a shipment of the order is booked, dispatched, in transit or in exception
    (DS-283): record the delivery of goods on the road first (its ePOD is always accepted), and have a
    booked shipment cancelled by its shipper. What was still outstanding on each line becomes its
    cancelled_quantity.

    Deprecated for a partly delivered order (DS-281): use POST /orders/{order_id}/close-remainder, which
    keeps the delivered part (status closed). Until the sunset, 2027-10-25T00:00:00Z (12 months'
    notice), cancelling a partially_fulfilled order still works and the answer carries Deprecation and
    Sunset; the delivered goods stay a completed trade at their delivered value. From the sunset it is
    refused with 409 use_close_remainder. SDKs: branch on the code; nothing changes for submitted or
    accepted orders.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderCancel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Order]
    """

    kwargs = _get_kwargs(
        order_id=order_id,
        body=body,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    order_id: str,
    *,
    client: AuthenticatedClient,
    body: OrderCancel | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Order | None:
    """Buyer or supplier cancels an order before it is fulfilled (emits order.cancelled)

     Either party, while the order is submitted, accepted or partially fulfilled. Refused with 409
    shipment_in_flight while a shipment of the order is booked, dispatched, in transit or in exception
    (DS-283): record the delivery of goods on the road first (its ePOD is always accepted), and have a
    booked shipment cancelled by its shipper. What was still outstanding on each line becomes its
    cancelled_quantity.

    Deprecated for a partly delivered order (DS-281): use POST /orders/{order_id}/close-remainder, which
    keeps the delivered part (status closed). Until the sunset, 2027-10-25T00:00:00Z (12 months'
    notice), cancelling a partially_fulfilled order still works and the answer carries Deprecation and
    Sunset; the delivered goods stay a completed trade at their delivered value. From the sunset it is
    refused with 409 use_close_remainder. SDKs: branch on the code; nothing changes for submitted or
    accepted orders.

    Args:
        order_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):
        body (OrderCancel | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Order
    """

    return (
        await asyncio_detailed(
            order_id=order_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
