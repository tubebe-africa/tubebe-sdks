# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.fiscal_branch_list import FiscalBranchList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/e-invoicing/branches",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> FiscalBranchList | None:
    if response.status_code == 200:
        response_200 = FiscalBranchList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[FiscalBranchList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[FiscalBranchList]:
    """Your KRA branches, each with the outlet mapped to it (KRA eTIMS)

     The KRA branches (bhfId) of your active eTIMS registration, oldest first, with the issuing OSCU
    solution of each and the location (outlet) mapped to it. An outlet must be mapped for its stock to
    be reported to KRA and for an accepted import or purchase to be received into stock
    (waiting_receipts counts those that wait).

    Args:
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FiscalBranchList]
    """

    kwargs = _get_kwargs(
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
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> FiscalBranchList | None:
    """Your KRA branches, each with the outlet mapped to it (KRA eTIMS)

     The KRA branches (bhfId) of your active eTIMS registration, oldest first, with the issuing OSCU
    solution of each and the location (outlet) mapped to it. An outlet must be mapped for its stock to
    be reported to KRA and for an accepted import or purchase to be received into stock
    (waiting_receipts counts those that wait).

    Args:
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FiscalBranchList
    """

    return sync_detailed(
        client=client,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[FiscalBranchList]:
    """Your KRA branches, each with the outlet mapped to it (KRA eTIMS)

     The KRA branches (bhfId) of your active eTIMS registration, oldest first, with the issuing OSCU
    solution of each and the location (outlet) mapped to it. An outlet must be mapped for its stock to
    be reported to KRA and for an accepted import or purchase to be received into stock
    (waiting_receipts counts those that wait).

    Args:
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FiscalBranchList]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> FiscalBranchList | None:
    """Your KRA branches, each with the outlet mapped to it (KRA eTIMS)

     The KRA branches (bhfId) of your active eTIMS registration, oldest first, with the issuing OSCU
    solution of each and the location (outlet) mapped to it. An outlet must be mapped for its stock to
    be reported to KRA and for an accepted import or purchase to be received into stock
    (waiting_receipts counts those that wait).

    Args:
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FiscalBranchList
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
