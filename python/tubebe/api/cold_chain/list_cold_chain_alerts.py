# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cold_chain_alert_list import ColdChainAlertList
from ...models.list_cold_chain_alerts_kind import (
    ListColdChainAlertsKind,
)
from ...models.list_cold_chain_alerts_status import (
    ListColdChainAlertsStatus,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListColdChainAlertsStatus | Unset = UNSET,
    kind: ListColdChainAlertsKind | Unset = UNSET,
    consignment_id: str | Unset = UNSET,
    device_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status

    params["status"] = json_status

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind

    params["kind"] = json_kind

    params["consignment_id"] = consignment_id

    params["device_id"] = device_id

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cold-chain-alerts",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ColdChainAlertList | None:
    if response.status_code == 200:
        response_200 = ColdChainAlertList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ColdChainAlertList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    status: ListColdChainAlertsStatus | Unset = UNSET,
    kind: ListColdChainAlertsKind | Unset = UNSET,
    consignment_id: str | Unset = UNSET,
    device_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ColdChainAlertList]:
    """Your cold-chain alerts: excursions, cumulative breaches, silent devices

    Args:
        status (ListColdChainAlertsStatus | Unset):
        kind (ListColdChainAlertsKind | Unset):
        consignment_id (str | Unset):
        device_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ColdChainAlertList]
    """

    kwargs = _get_kwargs(
        status=status,
        kind=kind,
        consignment_id=consignment_id,
        device_id=device_id,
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
    status: ListColdChainAlertsStatus | Unset = UNSET,
    kind: ListColdChainAlertsKind | Unset = UNSET,
    consignment_id: str | Unset = UNSET,
    device_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ColdChainAlertList | None:
    """Your cold-chain alerts: excursions, cumulative breaches, silent devices

    Args:
        status (ListColdChainAlertsStatus | Unset):
        kind (ListColdChainAlertsKind | Unset):
        consignment_id (str | Unset):
        device_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ColdChainAlertList
    """

    return sync_detailed(
        client=client,
        status=status,
        kind=kind,
        consignment_id=consignment_id,
        device_id=device_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    status: ListColdChainAlertsStatus | Unset = UNSET,
    kind: ListColdChainAlertsKind | Unset = UNSET,
    consignment_id: str | Unset = UNSET,
    device_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[ColdChainAlertList]:
    """Your cold-chain alerts: excursions, cumulative breaches, silent devices

    Args:
        status (ListColdChainAlertsStatus | Unset):
        kind (ListColdChainAlertsKind | Unset):
        consignment_id (str | Unset):
        device_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ColdChainAlertList]
    """

    kwargs = _get_kwargs(
        status=status,
        kind=kind,
        consignment_id=consignment_id,
        device_id=device_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    status: ListColdChainAlertsStatus | Unset = UNSET,
    kind: ListColdChainAlertsKind | Unset = UNSET,
    consignment_id: str | Unset = UNSET,
    device_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> ColdChainAlertList | None:
    """Your cold-chain alerts: excursions, cumulative breaches, silent devices

    Args:
        status (ListColdChainAlertsStatus | Unset):
        kind (ListColdChainAlertsKind | Unset):
        consignment_id (str | Unset):
        device_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ColdChainAlertList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            kind=kind,
            consignment_id=consignment_id,
            device_id=device_id,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
