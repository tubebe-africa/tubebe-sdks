# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.rfi_submission import RfiSubmission
from ...models.rfi_submission_create import RfiSubmissionCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: RfiSubmissionCreate | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/rfi/submission",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RfiSubmission | None:
    if response.status_code == 200:
        response_200 = RfiSubmission.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RfiSubmission]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RfiSubmissionCreate | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[RfiSubmission]:
    """Submit the answers (once)

     Submits the saved answers, merged with any sent in the body, after the full check: every role's
    subtype, etims_registered and payment_preference, and both months of every count or amount given
    (the busiest at least the typical one); a 422 lists what is missing or wrong. Records the
    submission's stable ID (submission_id, rfs_) and the notice version shown, and the answers can no
    longer change. Submitting again answers the same receipt with Idempotent-Replayed true (no
    Idempotency-Key needed: an RFI is submitted once). The token as for PATCH. While rfi_enabled is off
    this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (RfiSubmissionCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RfiSubmission]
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
    body: RfiSubmissionCreate | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> RfiSubmission | None:
    """Submit the answers (once)

     Submits the saved answers, merged with any sent in the body, after the full check: every role's
    subtype, etims_registered and payment_preference, and both months of every count or amount given
    (the busiest at least the typical one); a 422 lists what is missing or wrong. Records the
    submission's stable ID (submission_id, rfs_) and the notice version shown, and the answers can no
    longer change. Submitting again answers the same receipt with Idempotent-Replayed true (no
    Idempotency-Key needed: an RFI is submitted once). The token as for PATCH. While rfi_enabled is off
    this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (RfiSubmissionCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RfiSubmission
    """

    return sync_detailed(
        client=client,
        body=body,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RfiSubmissionCreate | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[RfiSubmission]:
    """Submit the answers (once)

     Submits the saved answers, merged with any sent in the body, after the full check: every role's
    subtype, etims_registered and payment_preference, and both months of every count or amount given
    (the busiest at least the typical one); a 422 lists what is missing or wrong. Records the
    submission's stable ID (submission_id, rfs_) and the notice version shown, and the answers can no
    longer change. Submitting again answers the same receipt with Idempotent-Replayed true (no
    Idempotency-Key needed: an RFI is submitted once). The token as for PATCH. While rfi_enabled is off
    this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (RfiSubmissionCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RfiSubmission]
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
    body: RfiSubmissionCreate | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> RfiSubmission | None:
    """Submit the answers (once)

     Submits the saved answers, merged with any sent in the body, after the full check: every role's
    subtype, etims_registered and payment_preference, and both months of every count or amount given
    (the busiest at least the typical one); a 422 lists what is missing or wrong. Records the
    submission's stable ID (submission_id, rfs_) and the notice version shown, and the answers can no
    longer change. Submitting again answers the same receipt with Idempotent-Replayed true (no
    Idempotency-Key needed: an RFI is submitted once). The token as for PATCH. While rfi_enabled is off
    this operation answers 404 exactly as an unknown path.

    Args:
        tubebe_version (str | Unset):
        body (RfiSubmissionCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RfiSubmission
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            tubebe_version=tubebe_version,
        )
    ).parsed
