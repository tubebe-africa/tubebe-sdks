# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.fiscal_branch import FiscalBranch
from ...models.fiscal_branch_location import FiscalBranchLocation
from ...types import UNSET, Response, Unset


def _get_kwargs(
    branch_id: str,
    *,
    body: FiscalBranchLocation,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/e-invoicing/branches/{branch_id}/location".format(
            branch_id=quote(str(branch_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> FiscalBranch | None:
    if response.status_code == 200:
        response_200 = FiscalBranch.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[FiscalBranch]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    branch_id: str,
    *,
    client: AuthenticatedClient,
    body: FiscalBranchLocation,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[FiscalBranch]:
    """Map one of your outlets to a KRA branch (or unmap it with null)

     One location per branch, and a location in one KRA branch at most (409
    etims_location_mapped_elsewhere: unmap it there first). A location that is not your own is 422
    not_found. Once mapped, accepted imports and purchases waiting for an outlet (stock_receipt
    no_location) are received there, and the outlet's inventory movements are reported to KRA from then
    on; movements recorded while it was unmapped stay skipped (no_fiscal_branch): the next stock master
    KRA receives carries the whole quantity on hand. The same mapping again answers the branch as it
    stands. If-Match is optional (412 when stale). 403 etims_not_enabled while eTIMS is off for you.

    Args:
        branch_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (FiscalBranchLocation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FiscalBranch]
    """

    kwargs = _get_kwargs(
        branch_id=branch_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    branch_id: str,
    *,
    client: AuthenticatedClient,
    body: FiscalBranchLocation,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> FiscalBranch | None:
    """Map one of your outlets to a KRA branch (or unmap it with null)

     One location per branch, and a location in one KRA branch at most (409
    etims_location_mapped_elsewhere: unmap it there first). A location that is not your own is 422
    not_found. Once mapped, accepted imports and purchases waiting for an outlet (stock_receipt
    no_location) are received there, and the outlet's inventory movements are reported to KRA from then
    on; movements recorded while it was unmapped stay skipped (no_fiscal_branch): the next stock master
    KRA receives carries the whole quantity on hand. The same mapping again answers the branch as it
    stands. If-Match is optional (412 when stale). 403 etims_not_enabled while eTIMS is off for you.

    Args:
        branch_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (FiscalBranchLocation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FiscalBranch
    """

    return sync_detailed(
        branch_id=branch_id,
        client=client,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    branch_id: str,
    *,
    client: AuthenticatedClient,
    body: FiscalBranchLocation,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[FiscalBranch]:
    """Map one of your outlets to a KRA branch (or unmap it with null)

     One location per branch, and a location in one KRA branch at most (409
    etims_location_mapped_elsewhere: unmap it there first). A location that is not your own is 422
    not_found. Once mapped, accepted imports and purchases waiting for an outlet (stock_receipt
    no_location) are received there, and the outlet's inventory movements are reported to KRA from then
    on; movements recorded while it was unmapped stay skipped (no_fiscal_branch): the next stock master
    KRA receives carries the whole quantity on hand. The same mapping again answers the branch as it
    stands. If-Match is optional (412 when stale). 403 etims_not_enabled while eTIMS is off for you.

    Args:
        branch_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (FiscalBranchLocation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FiscalBranch]
    """

    kwargs = _get_kwargs(
        branch_id=branch_id,
        body=body,
        if_match=if_match,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    branch_id: str,
    *,
    client: AuthenticatedClient,
    body: FiscalBranchLocation,
    if_match: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> FiscalBranch | None:
    """Map one of your outlets to a KRA branch (or unmap it with null)

     One location per branch, and a location in one KRA branch at most (409
    etims_location_mapped_elsewhere: unmap it there first). A location that is not your own is 422
    not_found. Once mapped, accepted imports and purchases waiting for an outlet (stock_receipt
    no_location) are received there, and the outlet's inventory movements are reported to KRA from then
    on; movements recorded while it was unmapped stay skipped (no_fiscal_branch): the next stock master
    KRA receives carries the whole quantity on hand. The same mapping again answers the branch as it
    stands. If-Match is optional (412 when stale). 403 etims_not_enabled while eTIMS is off for you.

    Args:
        branch_id (str):
        if_match (str | Unset):
        tubebe_version (str | Unset):
        body (FiscalBranchLocation):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FiscalBranch
    """

    return (
        await asyncio_detailed(
            branch_id=branch_id,
            client=client,
            body=body,
            if_match=if_match,
            tubebe_version=tubebe_version,
        )
    ).parsed
