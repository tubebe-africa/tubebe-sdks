# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.webhook_endpoint import WebhookEndpoint
from ...models.webhook_endpoint_update import WebhookEndpointUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    endpoint_id: str,
    *,
    body: WebhookEndpointUpdate,
    tubebe_approval: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_approval, Unset):
        headers["Tubebe-Approval"] = tubebe_approval

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/webhook-endpoints/{endpoint_id}".format(
            endpoint_id=quote(str(endpoint_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> WebhookEndpoint | None:
    if response.status_code == 200:
        response_200 = WebhookEndpoint.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[WebhookEndpoint]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    endpoint_id: str,
    *,
    client: AuthenticatedClient,
    body: WebhookEndpointUpdate,
    tubebe_approval: str | Unset = UNSET,
) -> Response[WebhookEndpoint]:
    """Change URL, event types or status

     While Tubebe has contained the endpoint (incident response; it is then `disabled`), its URL, event
    types and status cannot change until Tubebe lifts the containment: `409 endpoint_contained`. Its
    description can.

    Args:
        endpoint_id (str):
        tubebe_approval (str | Unset):
        body (WebhookEndpointUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookEndpoint]
    """

    kwargs = _get_kwargs(
        endpoint_id=endpoint_id,
        body=body,
        tubebe_approval=tubebe_approval,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    endpoint_id: str,
    *,
    client: AuthenticatedClient,
    body: WebhookEndpointUpdate,
    tubebe_approval: str | Unset = UNSET,
) -> WebhookEndpoint | None:
    """Change URL, event types or status

     While Tubebe has contained the endpoint (incident response; it is then `disabled`), its URL, event
    types and status cannot change until Tubebe lifts the containment: `409 endpoint_contained`. Its
    description can.

    Args:
        endpoint_id (str):
        tubebe_approval (str | Unset):
        body (WebhookEndpointUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        WebhookEndpoint
    """

    return sync_detailed(
        endpoint_id=endpoint_id,
        client=client,
        body=body,
        tubebe_approval=tubebe_approval,
    ).parsed


async def asyncio_detailed(
    endpoint_id: str,
    *,
    client: AuthenticatedClient,
    body: WebhookEndpointUpdate,
    tubebe_approval: str | Unset = UNSET,
) -> Response[WebhookEndpoint]:
    """Change URL, event types or status

     While Tubebe has contained the endpoint (incident response; it is then `disabled`), its URL, event
    types and status cannot change until Tubebe lifts the containment: `409 endpoint_contained`. Its
    description can.

    Args:
        endpoint_id (str):
        tubebe_approval (str | Unset):
        body (WebhookEndpointUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookEndpoint]
    """

    kwargs = _get_kwargs(
        endpoint_id=endpoint_id,
        body=body,
        tubebe_approval=tubebe_approval,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    endpoint_id: str,
    *,
    client: AuthenticatedClient,
    body: WebhookEndpointUpdate,
    tubebe_approval: str | Unset = UNSET,
) -> WebhookEndpoint | None:
    """Change URL, event types or status

     While Tubebe has contained the endpoint (incident response; it is then `disabled`), its URL, event
    types and status cannot change until Tubebe lifts the containment: `409 endpoint_contained`. Its
    description can.

    Args:
        endpoint_id (str):
        tubebe_approval (str | Unset):
        body (WebhookEndpointUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        WebhookEndpoint
    """

    return (
        await asyncio_detailed(
            endpoint_id=endpoint_id,
            client=client,
            body=body,
            tubebe_approval=tubebe_approval,
        )
    ).parsed
