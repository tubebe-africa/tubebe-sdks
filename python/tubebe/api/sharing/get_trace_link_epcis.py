# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.epcis_document import EPCISDocument
from ...types import Response


def _get_kwargs(
    trace_token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/trace-links/{trace_token}/epcis".format(
            trace_token=quote(str(trace_token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EPCISDocument | None:
    if response.status_code == 200:
        response_200 = EPCISDocument.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EPCISDocument]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trace_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[EPCISDocument]:
    """Shared access by link, as EPCIS 2.0 JSON-LD for the buyer’s system

    Args:
        trace_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EPCISDocument]
    """

    kwargs = _get_kwargs(
        trace_token=trace_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    trace_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> EPCISDocument | None:
    """Shared access by link, as EPCIS 2.0 JSON-LD for the buyer’s system

    Args:
        trace_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EPCISDocument
    """

    return sync_detailed(
        trace_token=trace_token,
        client=client,
    ).parsed


async def asyncio_detailed(
    trace_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[EPCISDocument]:
    """Shared access by link, as EPCIS 2.0 JSON-LD for the buyer’s system

    Args:
        trace_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EPCISDocument]
    """

    kwargs = _get_kwargs(
        trace_token=trace_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trace_token: str,
    *,
    client: AuthenticatedClient | Client,
) -> EPCISDocument | None:
    """Shared access by link, as EPCIS 2.0 JSON-LD for the buyer’s system

    Args:
        trace_token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EPCISDocument
    """

    return (
        await asyncio_detailed(
            trace_token=trace_token,
            client=client,
        )
    ).parsed
