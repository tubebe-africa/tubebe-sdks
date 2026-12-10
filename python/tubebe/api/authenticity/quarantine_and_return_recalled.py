# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recall_quarantine import RecallQuarantine
from ...types import UNSET, Response, Unset


def _get_kwargs(
    notice_id: str,
    *,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/recall-notices/{notice_id}/quarantine-and-return".format(
            notice_id=quote(str(notice_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RecallQuarantine | None:
    if response.status_code == 200:
        response_200 = RecallQuarantine.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RecallQuarantine]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    notice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[RecallQuarantine]:
    """Quarantine everything you hold of a recalled batch and ask the brand owner to take it back

     One button for a holder. Every unit of the recalled batches you hold unquarantined is quarantined
    (one quarantine stock movement per stock item and batch, referencing the recall), the notice is
    acknowledged, and the brand owner sees your return request in its recall report. Repeating it
    quarantines only what arrived since. A person signed in to the Workspace (403 person_required); 409
    invalid_state once the recall is withdrawn.

    Args:
        notice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RecallQuarantine]
    """

    kwargs = _get_kwargs(
        notice_id=notice_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    notice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> RecallQuarantine | None:
    """Quarantine everything you hold of a recalled batch and ask the brand owner to take it back

     One button for a holder. Every unit of the recalled batches you hold unquarantined is quarantined
    (one quarantine stock movement per stock item and batch, referencing the recall), the notice is
    acknowledged, and the brand owner sees your return request in its recall report. Repeating it
    quarantines only what arrived since. A person signed in to the Workspace (403 person_required); 409
    invalid_state once the recall is withdrawn.

    Args:
        notice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RecallQuarantine
    """

    return sync_detailed(
        notice_id=notice_id,
        client=client,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    notice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[RecallQuarantine]:
    """Quarantine everything you hold of a recalled batch and ask the brand owner to take it back

     One button for a holder. Every unit of the recalled batches you hold unquarantined is quarantined
    (one quarantine stock movement per stock item and batch, referencing the recall), the notice is
    acknowledged, and the brand owner sees your return request in its recall report. Repeating it
    quarantines only what arrived since. A person signed in to the Workspace (403 person_required); 409
    invalid_state once the recall is withdrawn.

    Args:
        notice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RecallQuarantine]
    """

    kwargs = _get_kwargs(
        notice_id=notice_id,
        idempotency_key=idempotency_key,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    notice_id: str,
    *,
    client: AuthenticatedClient,
    idempotency_key: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> RecallQuarantine | None:
    """Quarantine everything you hold of a recalled batch and ask the brand owner to take it back

     One button for a holder. Every unit of the recalled batches you hold unquarantined is quarantined
    (one quarantine stock movement per stock item and batch, referencing the recall), the notice is
    acknowledged, and the brand owner sees your return request in its recall report. Repeating it
    quarantines only what arrived since. A person signed in to the Workspace (403 person_required); 409
    invalid_state once the recall is withdrawn.

    Args:
        notice_id (str):
        idempotency_key (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RecallQuarantine
    """

    return (
        await asyncio_detailed(
            notice_id=notice_id,
            client=client,
            idempotency_key=idempotency_key,
            tubebe_version=tubebe_version,
        )
    ).parsed
