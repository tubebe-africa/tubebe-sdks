# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.mapping_template_list import MappingTemplateList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    template: str | Unset = UNSET,
    document: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    params["template"] = template

    params["document"] = document

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/mapping-templates",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> MappingTemplateList | None:
    if response.status_code == 200:
        response_200 = MappingTemplateList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[MappingTemplateList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    template: str | Unset = UNSET,
    document: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[MappingTemplateList]:
    """Tubebe's mapping template library, with each template's reports

     Every version of every template in Tubebe's own library, in order of reference (name@version): its
    field map, its code lists (a partner profile may override the overridable ones only), its coverage
    report (what it carries, defaults, computes, refuses and ignores), its data-class report (the
    highest class it can write and where personal data goes), its certification report and its
    deprecation dates. The library is the same for every organisation. A connection's templates are
    those its connector version names (GET /connectors). While connector_kit_enabled is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        template (str | Unset):
        document (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MappingTemplateList]
    """

    kwargs = _get_kwargs(
        template=template,
        document=document,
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
    template: str | Unset = UNSET,
    document: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> MappingTemplateList | None:
    """Tubebe's mapping template library, with each template's reports

     Every version of every template in Tubebe's own library, in order of reference (name@version): its
    field map, its code lists (a partner profile may override the overridable ones only), its coverage
    report (what it carries, defaults, computes, refuses and ignores), its data-class report (the
    highest class it can write and where personal data goes), its certification report and its
    deprecation dates. The library is the same for every organisation. A connection's templates are
    those its connector version names (GET /connectors). While connector_kit_enabled is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        template (str | Unset):
        document (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MappingTemplateList
    """

    return sync_detailed(
        client=client,
        template=template,
        document=document,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    template: str | Unset = UNSET,
    document: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[MappingTemplateList]:
    """Tubebe's mapping template library, with each template's reports

     Every version of every template in Tubebe's own library, in order of reference (name@version): its
    field map, its code lists (a partner profile may override the overridable ones only), its coverage
    report (what it carries, defaults, computes, refuses and ignores), its data-class report (the
    highest class it can write and where personal data goes), its certification report and its
    deprecation dates. The library is the same for every organisation. A connection's templates are
    those its connector version names (GET /connectors). While connector_kit_enabled is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        template (str | Unset):
        document (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MappingTemplateList]
    """

    kwargs = _get_kwargs(
        template=template,
        document=document,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    template: str | Unset = UNSET,
    document: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> MappingTemplateList | None:
    """Tubebe's mapping template library, with each template's reports

     Every version of every template in Tubebe's own library, in order of reference (name@version): its
    field map, its code lists (a partner profile may override the overridable ones only), its coverage
    report (what it carries, defaults, computes, refuses and ignores), its data-class report (the
    highest class it can write and where personal data goes), its certification report and its
    deprecation dates. The library is the same for every organisation. A connection's templates are
    those its connector version names (GET /connectors). While connector_kit_enabled is off for your
    organisation (sandbox on, production off) this operation answers 404 exactly as an unknown path
    (text, not a problem).

    Args:
        template (str | Unset):
        document (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MappingTemplateList
    """

    return (
        await asyncio_detailed(
            client=client,
            template=template,
            document=document,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
