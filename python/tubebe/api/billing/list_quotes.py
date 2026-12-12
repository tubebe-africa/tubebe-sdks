# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.organization_quote_list import OrganizationQuoteList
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
        "url": "/quotes",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> OrganizationQuoteList | None:
    if response.status_code == 200:
        response_200 = OrganizationQuoteList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[OrganizationQuoteList]:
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
) -> Response[OrganizationQuoteList]:
    """The quotes Tubebe sent your organisation (a re-quote, a renewal, an upgrade), newest first

     The quotes of a "Join the network" request that onboarding linked to your organisation, once sent:
    awaiting an answer (sent), past their deadline (expired), accepted or declined. An answered or
    expired quote is listed for 90 days, as its e-mailed link works. Each is the quote as its link shows
    it (GET /quote): never a price item or anything internal. At most 100, newest first (has_more says
    whether there are more). While quotes_enabled is off this operation answers 404 exactly as an
    unknown path (production: off).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationQuoteList]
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
) -> OrganizationQuoteList | None:
    """The quotes Tubebe sent your organisation (a re-quote, a renewal, an upgrade), newest first

     The quotes of a "Join the network" request that onboarding linked to your organisation, once sent:
    awaiting an answer (sent), past their deadline (expired), accepted or declined. An answered or
    expired quote is listed for 90 days, as its e-mailed link works. Each is the quote as its link shows
    it (GET /quote): never a price item or anything internal. At most 100, newest first (has_more says
    whether there are more). While quotes_enabled is off this operation answers 404 exactly as an
    unknown path (production: off).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationQuoteList
    """

    return sync_detailed(
        client=client,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    tubebe_version: str | Unset = UNSET,
) -> Response[OrganizationQuoteList]:
    """The quotes Tubebe sent your organisation (a re-quote, a renewal, an upgrade), newest first

     The quotes of a "Join the network" request that onboarding linked to your organisation, once sent:
    awaiting an answer (sent), past their deadline (expired), accepted or declined. An answered or
    expired quote is listed for 90 days, as its e-mailed link works. Each is the quote as its link shows
    it (GET /quote): never a price item or anything internal. At most 100, newest first (has_more says
    whether there are more). While quotes_enabled is off this operation answers 404 exactly as an
    unknown path (production: off).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationQuoteList]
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
) -> OrganizationQuoteList | None:
    """The quotes Tubebe sent your organisation (a re-quote, a renewal, an upgrade), newest first

     The quotes of a "Join the network" request that onboarding linked to your organisation, once sent:
    awaiting an answer (sent), past their deadline (expired), accepted or declined. An answered or
    expired quote is listed for 90 days, as its e-mailed link works. Each is the quote as its link shows
    it (GET /quote): never a price item or anything internal. At most 100, newest first (has_more says
    whether there are more). While quotes_enabled is off this operation answers 404 exactly as an
    unknown path (production: off).

    Args:
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationQuoteList
    """

    return (
        await asyncio_detailed(
            client=client,
            tubebe_version=tubebe_version,
        )
    ).parsed
