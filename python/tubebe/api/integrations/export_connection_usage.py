# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
import datetime
from http import HTTPStatus
from io import BytesIO
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    *,
    from_: datetime.date,
    to: datetime.date,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_from_ = from_.isoformat()
    params["from"] = json_from_

    json_to = to.isoformat()
    params["to"] = json_to

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/connection-usage/export",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> File | None:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    from_: datetime.date,
    to: datetime.date,
    tubebe_version: str | Unset = UNSET,
) -> Response[File]:
    """Download your connector usage and rated charges by day, connection and meter (CSV)

     A CSV for the period from `from` to `to` (dates in East Africa Time, both included, at most 366
    days). One `usage` row per day and connection, meter api_call: the calls, the part not billed (a
    connector's own sync within the fair use, or an exemption) and the billable part, by the rule rating
    uses (the row with no connection is your own application's calls). One `charge` row per charge
    Tubebe's rating posted for you in the period (production: your billing book; sandbox: the rehearsal
    book), with its meter contract, amount and status. Columns: date, record, connection_id,
    connection_name, meter, calls, calls_not_billed, calls_billable, charge_subject, charge_kind,
    charge_status, charge_amount, currency. Your organisation's data only. A spending cap never blocks
    it. While connect_usage_export is off for your organisation (off in both environments) this
    operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        from_ (datetime.date):
        to (datetime.date):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        tubebe_version=tubebe_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    from_: datetime.date,
    to: datetime.date,
    tubebe_version: str | Unset = UNSET,
) -> File | None:
    """Download your connector usage and rated charges by day, connection and meter (CSV)

     A CSV for the period from `from` to `to` (dates in East Africa Time, both included, at most 366
    days). One `usage` row per day and connection, meter api_call: the calls, the part not billed (a
    connector's own sync within the fair use, or an exemption) and the billable part, by the rule rating
    uses (the row with no connection is your own application's calls). One `charge` row per charge
    Tubebe's rating posted for you in the period (production: your billing book; sandbox: the rehearsal
    book), with its meter contract, amount and status. Columns: date, record, connection_id,
    connection_name, meter, calls, calls_not_billed, calls_billable, charge_subject, charge_kind,
    charge_status, charge_amount, currency. Your organisation's data only. A spending cap never blocks
    it. While connect_usage_export is off for your organisation (off in both environments) this
    operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        from_ (datetime.date):
        to (datetime.date):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return sync_detailed(
        client=client,
        from_=from_,
        to=to,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    from_: datetime.date,
    to: datetime.date,
    tubebe_version: str | Unset = UNSET,
) -> Response[File]:
    """Download your connector usage and rated charges by day, connection and meter (CSV)

     A CSV for the period from `from` to `to` (dates in East Africa Time, both included, at most 366
    days). One `usage` row per day and connection, meter api_call: the calls, the part not billed (a
    connector's own sync within the fair use, or an exemption) and the billable part, by the rule rating
    uses (the row with no connection is your own application's calls). One `charge` row per charge
    Tubebe's rating posted for you in the period (production: your billing book; sandbox: the rehearsal
    book), with its meter contract, amount and status. Columns: date, record, connection_id,
    connection_name, meter, calls, calls_not_billed, calls_billable, charge_subject, charge_kind,
    charge_status, charge_amount, currency. Your organisation's data only. A spending cap never blocks
    it. While connect_usage_export is off for your organisation (off in both environments) this
    operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        from_ (datetime.date):
        to (datetime.date):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    from_: datetime.date,
    to: datetime.date,
    tubebe_version: str | Unset = UNSET,
) -> File | None:
    """Download your connector usage and rated charges by day, connection and meter (CSV)

     A CSV for the period from `from` to `to` (dates in East Africa Time, both included, at most 366
    days). One `usage` row per day and connection, meter api_call: the calls, the part not billed (a
    connector's own sync within the fair use, or an exemption) and the billable part, by the rule rating
    uses (the row with no connection is your own application's calls). One `charge` row per charge
    Tubebe's rating posted for you in the period (production: your billing book; sandbox: the rehearsal
    book), with its meter contract, amount and status. Columns: date, record, connection_id,
    connection_name, meter, calls, calls_not_billed, calls_billable, charge_subject, charge_kind,
    charge_status, charge_amount, currency. Your organisation's data only. A spending cap never blocks
    it. While connect_usage_export is off for your organisation (off in both environments) this
    operation answers 404 exactly as an unknown path (text, not a problem).

    Args:
        from_ (datetime.date):
        to (datetime.date):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return (
        await asyncio_detailed(
            client=client,
            from_=from_,
            to=to,
            tubebe_version=tubebe_version,
        )
    ).parsed
