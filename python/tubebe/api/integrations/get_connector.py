# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.connector import Connector
from ...types import UNSET, Response, Unset


def _get_kwargs(
    connector: str,
    *,
    version: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["version"] = version

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/connectors/{connector}".format(
            connector=quote(str(connector), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Connector | None:
    if response.status_code == 200:
        response_200 = Connector.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Connector]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    connector: str,
    *,
    client: AuthenticatedClient,
    version: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Connector]:
    """A catalogued connector, at its current version or the one named

     While connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connector (str):
        version (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Connector]
    """

    kwargs = _get_kwargs(
        connector=connector,
        version=version,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    connector: str,
    *,
    client: AuthenticatedClient,
    version: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Connector | None:
    """A catalogued connector, at its current version or the one named

     While connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connector (str):
        version (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Connector
    """

    return sync_detailed(
        connector=connector,
        client=client,
        version=version,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    connector: str,
    *,
    client: AuthenticatedClient,
    version: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[Connector]:
    """A catalogued connector, at its current version or the one named

     While connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connector (str):
        version (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Connector]
    """

    kwargs = _get_kwargs(
        connector=connector,
        version=version,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    connector: str,
    *,
    client: AuthenticatedClient,
    version: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Connector | None:
    """A catalogued connector, at its current version or the one named

     While connector_kit_enabled is off for your organisation (sandbox on, production off) this operation
    answers 404 exactly as an unknown path (text, not a problem).

    Args:
        connector (str):
        version (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Connector
    """

    return (
        await asyncio_detailed(
            connector=connector,
            client=client,
            version=version,
            tubebe_version=tubebe_version,
        )
    ).parsed
