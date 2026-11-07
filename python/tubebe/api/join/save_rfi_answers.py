# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.rfi_answers_save import RfiAnswersSave
from ...models.rfi_draft import RfiDraft
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RfiAnswersSave,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/rfi/answers",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RfiDraft | None:
    if response.status_code == 200:
        response_200 = RfiDraft.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RfiDraft]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RfiAnswersSave,
    tubebe_version: str | Unset = UNSET,
) -> Response[RfiDraft]:
    """Save answers as you go (a partial merge; incomplete answers are fine)

     Autosave. The body's answers merge into the saved ones: a field replaces the saved one, a count or
    an amount merges by month, null removes what it names. Every value is checked against the RFI spec
    (known fields and options, whole numbers 0 to 1,000,000,000, money as Money in KES, plain text notes
    of at most 2,000 characters); what is required to submit is not (see missing). Send the revision the
    form read: 412 when the answers were saved elsewhere since. The token as for GET /rfi, or as "token"
    in the body. 409 rfi_submitted once submitted. Every save is audited (the network range, never the
    address or the token). While rfi_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):
        body (RfiAnswersSave):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RfiDraft]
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
    body: RfiAnswersSave,
    tubebe_version: str | Unset = UNSET,
) -> RfiDraft | None:
    """Save answers as you go (a partial merge; incomplete answers are fine)

     Autosave. The body's answers merge into the saved ones: a field replaces the saved one, a count or
    an amount merges by month, null removes what it names. Every value is checked against the RFI spec
    (known fields and options, whole numbers 0 to 1,000,000,000, money as Money in KES, plain text notes
    of at most 2,000 characters); what is required to submit is not (see missing). Send the revision the
    form read: 412 when the answers were saved elsewhere since. The token as for GET /rfi, or as "token"
    in the body. 409 rfi_submitted once submitted. Every save is audited (the network range, never the
    address or the token). While rfi_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):
        body (RfiAnswersSave):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RfiDraft
    """

    return sync_detailed(
        client=client,
        body=body,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RfiAnswersSave,
    tubebe_version: str | Unset = UNSET,
) -> Response[RfiDraft]:
    """Save answers as you go (a partial merge; incomplete answers are fine)

     Autosave. The body's answers merge into the saved ones: a field replaces the saved one, a count or
    an amount merges by month, null removes what it names. Every value is checked against the RFI spec
    (known fields and options, whole numbers 0 to 1,000,000,000, money as Money in KES, plain text notes
    of at most 2,000 characters); what is required to submit is not (see missing). Send the revision the
    form read: 412 when the answers were saved elsewhere since. The token as for GET /rfi, or as "token"
    in the body. 409 rfi_submitted once submitted. Every save is audited (the network range, never the
    address or the token). While rfi_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):
        body (RfiAnswersSave):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RfiDraft]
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
    body: RfiAnswersSave,
    tubebe_version: str | Unset = UNSET,
) -> RfiDraft | None:
    """Save answers as you go (a partial merge; incomplete answers are fine)

     Autosave. The body's answers merge into the saved ones: a field replaces the saved one, a count or
    an amount merges by month, null removes what it names. Every value is checked against the RFI spec
    (known fields and options, whole numbers 0 to 1,000,000,000, money as Money in KES, plain text notes
    of at most 2,000 characters); what is required to submit is not (see missing). Send the revision the
    form read: 412 when the answers were saved elsewhere since. The token as for GET /rfi, or as "token"
    in the body. 409 rfi_submitted once submitted. Every save is audited (the network range, never the
    address or the token). While rfi_enabled is off this operation answers 404 exactly as an unknown
    path.

    Args:
        tubebe_version (str | Unset):
        body (RfiAnswersSave):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RfiDraft
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_version=tubebe_version,
        )
    ).parsed
