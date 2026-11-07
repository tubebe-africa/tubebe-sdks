# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.rfi_status_view import RfiStatusView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/rfi/status",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RfiStatusView | None:
    if response.status_code == 200:
        response_200 = RfiStatusView.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RfiStatusView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[RfiStatusView]:
    """Where a request for information stands

     The status, the deadline and the submission. quote is reserved for the quote to accept (the pricing
    lane's quote API): null until it exists. The token as for GET /rfi. While rfi_enabled is off this
    operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RfiStatusView]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> RfiStatusView | None:
    """Where a request for information stands

     The status, the deadline and the submission. quote is reserved for the quote to accept (the pricing
    lane's quote API): null until it exists. The token as for GET /rfi. While rfi_enabled is off this
    operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RfiStatusView
    """

    return sync_detailed(
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[RfiStatusView]:
    """Where a request for information stands

     The status, the deadline and the submission. quote is reserved for the quote to accept (the pricing
    lane's quote API): null until it exists. The token as for GET /rfi. While rfi_enabled is off this
    operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RfiStatusView]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> RfiStatusView | None:
    """Where a request for information stands

     The status, the deadline and the submission. quote is reserved for the quote to accept (the pricing
    lane's quote API): null until it exists. The token as for GET /rfi. While rfi_enabled is off this
    operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RfiStatusView
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
