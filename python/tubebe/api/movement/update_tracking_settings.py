# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.tracking_settings import TrackingSettings
from ...models.tracking_settings_update import TrackingSettingsUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: TrackingSettingsUpdate,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/organizations/me/tracking-settings",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> TrackingSettings | None:
    if response.status_code == 200:
        response_200 = TrackingSettings.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[TrackingSettings]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: TrackingSettingsUpdate,
    tubebe_version: str | Unset = UNSET,
) -> Response[TrackingSettings]:
    """Switch live tracking on or off for your organisation and confirm the driver notice (an Admin)

     By an Admin signed in to Tubebe ID (an API key or machine client gets 403 `person_required`, another
    role 403 `role_not_permitted`). Turning live tracking on needs driver_notice_version in the same
    request (422 `tracking_notice_required`): you confirm your drivers were given that version of the
    driver notice, and who confirmed and when are recorded. Turning it off ends every open session your
    organisation carries (sharing_off) in the same transaction and hides their positions at once. Behind
    movement_live_tracking (404 as an unknown path while off).

    Args:
        tubebe_version (str | Unset):
        body (TrackingSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TrackingSettings]
    """

    kwargs = _get_kwargs(
        body=body,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: TrackingSettingsUpdate,
    tubebe_version: str | Unset = UNSET,
) -> TrackingSettings | None:
    """Switch live tracking on or off for your organisation and confirm the driver notice (an Admin)

     By an Admin signed in to Tubebe ID (an API key or machine client gets 403 `person_required`, another
    role 403 `role_not_permitted`). Turning live tracking on needs driver_notice_version in the same
    request (422 `tracking_notice_required`): you confirm your drivers were given that version of the
    driver notice, and who confirmed and when are recorded. Turning it off ends every open session your
    organisation carries (sharing_off) in the same transaction and hides their positions at once. Behind
    movement_live_tracking (404 as an unknown path while off).

    Args:
        tubebe_version (str | Unset):
        body (TrackingSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TrackingSettings
    """

    return sync_detailed(
        client=client,
        body=body,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: TrackingSettingsUpdate,
    tubebe_version: str | Unset = UNSET,
) -> Response[TrackingSettings]:
    """Switch live tracking on or off for your organisation and confirm the driver notice (an Admin)

     By an Admin signed in to Tubebe ID (an API key or machine client gets 403 `person_required`, another
    role 403 `role_not_permitted`). Turning live tracking on needs driver_notice_version in the same
    request (422 `tracking_notice_required`): you confirm your drivers were given that version of the
    driver notice, and who confirmed and when are recorded. Turning it off ends every open session your
    organisation carries (sharing_off) in the same transaction and hides their positions at once. Behind
    movement_live_tracking (404 as an unknown path while off).

    Args:
        tubebe_version (str | Unset):
        body (TrackingSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TrackingSettings]
    """

    kwargs = _get_kwargs(
        body=body,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: TrackingSettingsUpdate,
    tubebe_version: str | Unset = UNSET,
) -> TrackingSettings | None:
    """Switch live tracking on or off for your organisation and confirm the driver notice (an Admin)

     By an Admin signed in to Tubebe ID (an API key or machine client gets 403 `person_required`, another
    role 403 `role_not_permitted`). Turning live tracking on needs driver_notice_version in the same
    request (422 `tracking_notice_required`): you confirm your drivers were given that version of the
    driver notice, and who confirmed and when are recorded. Turning it off ends every open session your
    organisation carries (sharing_off) in the same transaction and hides their positions at once. Behind
    movement_live_tracking (404 as an unknown path while off).

    Args:
        tubebe_version (str | Unset):
        body (TrackingSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TrackingSettings
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_version=tubebe_version,
        )
    ).parsed
