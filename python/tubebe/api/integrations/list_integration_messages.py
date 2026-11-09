# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.integration_message_list import IntegrationMessageList
from ...models.list_integration_messages_state import (
    ListIntegrationMessagesState,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    connection_id: str | Unset = UNSET,
    state: ListIntegrationMessagesState | Unset = UNSET,
    request_id: str | Unset = UNSET,
    correlation_id: str | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    event_id: str | Unset = UNSET,
    document_number: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["connection_id"] = connection_id

    json_state: str | Unset = UNSET
    if not isinstance(state, Unset):
        json_state = state

    params["state"] = json_state

    params["request_id"] = request_id

    params["correlation_id"] = correlation_id

    params["trade_id"] = trade_id

    params["event_id"] = event_id

    params["document_number"] = document_number

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/integration-messages",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> IntegrationMessageList | None:
    if response.status_code == 200:
        response_200 = IntegrationMessageList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[IntegrationMessageList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    connection_id: str | Unset = UNSET,
    state: ListIntegrationMessagesState | Unset = UNSET,
    request_id: str | Unset = UNSET,
    correlation_id: str | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    event_id: str | Unset = UNSET,
    document_number: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[IntegrationMessageList]:
    """Messages your connectors handled, by connection, state, request, correlation, trade, event or
    document number

     Newest last. Each message without its attempts (GET one message for those). While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str | Unset):
        state (ListIntegrationMessagesState | Unset):
        request_id (str | Unset):
        correlation_id (str | Unset):
        trade_id (str | Unset):
        event_id (str | Unset):
        document_number (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IntegrationMessageList]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        state=state,
        request_id=request_id,
        correlation_id=correlation_id,
        trade_id=trade_id,
        event_id=event_id,
        document_number=document_number,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    connection_id: str | Unset = UNSET,
    state: ListIntegrationMessagesState | Unset = UNSET,
    request_id: str | Unset = UNSET,
    correlation_id: str | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    event_id: str | Unset = UNSET,
    document_number: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> IntegrationMessageList | None:
    """Messages your connectors handled, by connection, state, request, correlation, trade, event or
    document number

     Newest last. Each message without its attempts (GET one message for those). While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str | Unset):
        state (ListIntegrationMessagesState | Unset):
        request_id (str | Unset):
        correlation_id (str | Unset):
        trade_id (str | Unset):
        event_id (str | Unset):
        document_number (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IntegrationMessageList
    """

    return sync_detailed(
        client=client,
        connection_id=connection_id,
        state=state,
        request_id=request_id,
        correlation_id=correlation_id,
        trade_id=trade_id,
        event_id=event_id,
        document_number=document_number,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    connection_id: str | Unset = UNSET,
    state: ListIntegrationMessagesState | Unset = UNSET,
    request_id: str | Unset = UNSET,
    correlation_id: str | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    event_id: str | Unset = UNSET,
    document_number: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[IntegrationMessageList]:
    """Messages your connectors handled, by connection, state, request, correlation, trade, event or
    document number

     Newest last. Each message without its attempts (GET one message for those). While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str | Unset):
        state (ListIntegrationMessagesState | Unset):
        request_id (str | Unset):
        correlation_id (str | Unset):
        trade_id (str | Unset):
        event_id (str | Unset):
        document_number (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IntegrationMessageList]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        state=state,
        request_id=request_id,
        correlation_id=correlation_id,
        trade_id=trade_id,
        event_id=event_id,
        document_number=document_number,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    connection_id: str | Unset = UNSET,
    state: ListIntegrationMessagesState | Unset = UNSET,
    request_id: str | Unset = UNSET,
    correlation_id: str | Unset = UNSET,
    trade_id: str | Unset = UNSET,
    event_id: str | Unset = UNSET,
    document_number: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> IntegrationMessageList | None:
    """Messages your connectors handled, by connection, state, request, correlation, trade, event or
    document number

     Newest last. Each message without its attempts (GET one message for those). While
    connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connection_id (str | Unset):
        state (ListIntegrationMessagesState | Unset):
        request_id (str | Unset):
        correlation_id (str | Unset):
        trade_id (str | Unset):
        event_id (str | Unset):
        document_number (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IntegrationMessageList
    """

    return (
        await asyncio_detailed(
            client=client,
            connection_id=connection_id,
            state=state,
            request_id=request_id,
            correlation_id=correlation_id,
            trade_id=trade_id,
            event_id=event_id,
            document_number=document_number,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
