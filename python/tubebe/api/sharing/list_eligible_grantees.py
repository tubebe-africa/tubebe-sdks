# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.eligible_grantee_list import EligibleGranteeList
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
        "url": "/consent/grantees",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EligibleGranteeList | None:
    if response.status_code == 200:
        response_200 = EligibleGranteeList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EligibleGranteeList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[EligibleGranteeList]:
    """The recipients you may share with (Tubebe-registered finance partners, insurers, regulators,
    auditors)

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EligibleGranteeList]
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
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> EligibleGranteeList | None:
    """The recipients you may share with (Tubebe-registered finance partners, insurers, regulators,
    auditors)

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EligibleGranteeList
    """

    return sync_detailed(
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[EligibleGranteeList]:
    """The recipients you may share with (Tubebe-registered finance partners, insurers, regulators,
    auditors)

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EligibleGranteeList]
    """

    kwargs = _get_kwargs(
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> EligibleGranteeList | None:
    """The recipients you may share with (Tubebe-registered finance partners, insurers, regulators,
    auditors)

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EligibleGranteeList
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
