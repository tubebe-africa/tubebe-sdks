# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_dictionary import ErrorDictionary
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
        "url": "/errors",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorDictionary | None:
    if response.status_code == 200:
        response_200 = ErrorDictionary.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorDictionary]:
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
) -> Response[ErrorDictionary]:
    """The error dictionary (every problem code, public, no token)

     Every problem `code` the API can answer, ordered by code: its title, the HTTP statuses it is
    returned with (empty when the code carries the status of the step it reports), its default
    `error_source` and its `suggested_action`, and `doc_url`, the code's page. Every problem response
    carries the same `doc_url`, `suggested_action` and `error_source` members (RFC 9457 extension
    members). The dictionary is generated from the code, is the one the developer portal publishes
    (Errors), is the same in every environment and is not paginated. Limited per address.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorDictionary]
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
) -> ErrorDictionary | None:
    """The error dictionary (every problem code, public, no token)

     Every problem `code` the API can answer, ordered by code: its title, the HTTP statuses it is
    returned with (empty when the code carries the status of the step it reports), its default
    `error_source` and its `suggested_action`, and `doc_url`, the code's page. Every problem response
    carries the same `doc_url`, `suggested_action` and `error_source` members (RFC 9457 extension
    members). The dictionary is generated from the code, is the one the developer portal publishes
    (Errors), is the same in every environment and is not paginated. Limited per address.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorDictionary
    """

    return sync_detailed(
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    tubebe_version: str | Unset = UNSET,
) -> Response[ErrorDictionary]:
    """The error dictionary (every problem code, public, no token)

     Every problem `code` the API can answer, ordered by code: its title, the HTTP statuses it is
    returned with (empty when the code carries the status of the step it reports), its default
    `error_source` and its `suggested_action`, and `doc_url`, the code's page. Every problem response
    carries the same `doc_url`, `suggested_action` and `error_source` members (RFC 9457 extension
    members). The dictionary is generated from the code, is the one the developer portal publishes
    (Errors), is the same in every environment and is not paginated. Limited per address.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorDictionary]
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
) -> ErrorDictionary | None:
    """The error dictionary (every problem code, public, no token)

     Every problem `code` the API can answer, ordered by code: its title, the HTTP statuses it is
    returned with (empty when the code carries the status of the step it reports), its default
    `error_source` and its `suggested_action`, and `doc_url`, the code's page. Every problem response
    carries the same `doc_url`, `suggested_action` and `error_source` members (RFC 9457 extension
    members). The dictionary is generated from the code, is the one the developer portal publishes
    (Errors), is the same in every environment and is not paginated. Limited per address.

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorDictionary
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
