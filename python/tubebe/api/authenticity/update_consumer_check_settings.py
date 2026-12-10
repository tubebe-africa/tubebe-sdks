# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.consumer_check_settings import ConsumerCheckSettings
from ...models.consumer_check_settings_update import ConsumerCheckSettingsUpdate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ConsumerCheckSettingsUpdate,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/organizations/me/consumer-check-settings",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConsumerCheckSettings | None:
    if response.status_code == 200:
        response_200 = ConsumerCheckSettings.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConsumerCheckSettings]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ConsumerCheckSettingsUpdate,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConsumerCheckSettings]:
    """Choose whether consumers checking packs you dispensed see your name (an Admin)

     By an Admin signed in to Tubebe ID (403 person_required for an API key or AI agent, 403
    role_not_permitted for another role). On: a consumer who checks a pack you dispensed is told your
    trading name and town. Off (the default): your town only. Who changed it and when are recorded.
    Behind consumer_verify_enabled.

    Args:
        tubebe_version (str | Unset):
        body (ConsumerCheckSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsumerCheckSettings]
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
    body: ConsumerCheckSettingsUpdate,
    tubebe_version: str | Unset = UNSET,
) -> ConsumerCheckSettings | None:
    """Choose whether consumers checking packs you dispensed see your name (an Admin)

     By an Admin signed in to Tubebe ID (403 person_required for an API key or AI agent, 403
    role_not_permitted for another role). On: a consumer who checks a pack you dispensed is told your
    trading name and town. Off (the default): your town only. Who changed it and when are recorded.
    Behind consumer_verify_enabled.

    Args:
        tubebe_version (str | Unset):
        body (ConsumerCheckSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsumerCheckSettings
    """

    return sync_detailed(
        client=client,
        body=body,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ConsumerCheckSettingsUpdate,
    tubebe_version: str | Unset = UNSET,
) -> Response[ConsumerCheckSettings]:
    """Choose whether consumers checking packs you dispensed see your name (an Admin)

     By an Admin signed in to Tubebe ID (403 person_required for an API key or AI agent, 403
    role_not_permitted for another role). On: a consumer who checks a pack you dispensed is told your
    trading name and town. Off (the default): your town only. Who changed it and when are recorded.
    Behind consumer_verify_enabled.

    Args:
        tubebe_version (str | Unset):
        body (ConsumerCheckSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConsumerCheckSettings]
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
    body: ConsumerCheckSettingsUpdate,
    tubebe_version: str | Unset = UNSET,
) -> ConsumerCheckSettings | None:
    """Choose whether consumers checking packs you dispensed see your name (an Admin)

     By an Admin signed in to Tubebe ID (403 person_required for an API key or AI agent, 403
    role_not_permitted for another role). On: a consumer who checks a pack you dispensed is told your
    trading name and town. Off (the default): your town only. Who changed it and when are recorded.
    Behind consumer_verify_enabled.

    Args:
        tubebe_version (str | Unset):
        body (ConsumerCheckSettingsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConsumerCheckSettings
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_version=tubebe_version,
        )
    ).parsed
