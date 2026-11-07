# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.network_profile import NetworkProfile
from ...models.network_recommendation import NetworkRecommendation
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: NetworkProfile,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/network-requests/recommendation",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> NetworkRecommendation | None:
    if response.status_code == 200:
        response_200 = NetworkRecommendation.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[NetworkRecommendation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkProfile,
    tubebe_version: str | Unset = UNSET,
) -> Response[NetworkRecommendation]:
    """Preview the recommended way in for your answers (nothing is stored)

     Public, unauthenticated and stateless: the "Join the network" form shows this result card before
    submission, and the applicant can change the answers and ask again. The same deterministic router as
    the intake (version in the answer); advice only, never binding and never a price. The body is the
    profile only (roles, conditional details, digital maturity, self-declared measures, objective): no
    name and no contact, and nothing is stored or logged. Limited to 60 per hour per network (429 with
    Retry-After). While network_join_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):
        body (NetworkProfile): The organisation's roles and conditional details, its digital
            maturity, its self-declared scale and its first objective. A conditional detail is refused
            (422 not_applicable) unless one of its roles is selected.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkRecommendation]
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
    client: AuthenticatedClient | Client,
    body: NetworkProfile,
    tubebe_version: str | Unset = UNSET,
) -> NetworkRecommendation | None:
    """Preview the recommended way in for your answers (nothing is stored)

     Public, unauthenticated and stateless: the "Join the network" form shows this result card before
    submission, and the applicant can change the answers and ask again. The same deterministic router as
    the intake (version in the answer); advice only, never binding and never a price. The body is the
    profile only (roles, conditional details, digital maturity, self-declared measures, objective): no
    name and no contact, and nothing is stored or logged. Limited to 60 per hour per network (429 with
    Retry-After). While network_join_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):
        body (NetworkProfile): The organisation's roles and conditional details, its digital
            maturity, its self-declared scale and its first objective. A conditional detail is refused
            (422 not_applicable) unless one of its roles is selected.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkRecommendation
    """

    return sync_detailed(
        client=client,
        body=body,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkProfile,
    tubebe_version: str | Unset = UNSET,
) -> Response[NetworkRecommendation]:
    """Preview the recommended way in for your answers (nothing is stored)

     Public, unauthenticated and stateless: the "Join the network" form shows this result card before
    submission, and the applicant can change the answers and ask again. The same deterministic router as
    the intake (version in the answer); advice only, never binding and never a price. The body is the
    profile only (roles, conditional details, digital maturity, self-declared measures, objective): no
    name and no contact, and nothing is stored or logged. Limited to 60 per hour per network (429 with
    Retry-After). While network_join_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):
        body (NetworkProfile): The organisation's roles and conditional details, its digital
            maturity, its self-declared scale and its first objective. A conditional detail is refused
            (422 not_applicable) unless one of its roles is selected.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NetworkRecommendation]
    """

    kwargs = _get_kwargs(
        body=body,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: NetworkProfile,
    tubebe_version: str | Unset = UNSET,
) -> NetworkRecommendation | None:
    """Preview the recommended way in for your answers (nothing is stored)

     Public, unauthenticated and stateless: the "Join the network" form shows this result card before
    submission, and the applicant can change the answers and ask again. The same deterministic router as
    the intake (version in the answer); advice only, never binding and never a price. The body is the
    profile only (roles, conditional details, digital maturity, self-declared measures, objective): no
    name and no contact, and nothing is stored or logged. Limited to 60 per hour per network (429 with
    Retry-After). While network_join_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):
        body (NetworkProfile): The organisation's roles and conditional details, its digital
            maturity, its self-declared scale and its first objective. A conditional detail is refused
            (422 not_applicable) unless one of its roles is selected.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NetworkRecommendation
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_version=tubebe_version,
        )
    ).parsed
