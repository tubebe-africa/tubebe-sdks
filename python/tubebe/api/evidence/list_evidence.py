# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.evidence_list import EvidenceList
from ...models.list_evidence_record_type import (
    ListEvidenceRecordType,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    record_type: ListEvidenceRecordType | Unset = UNSET,
    record_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(tubebe_version, Unset):
        headers["Tubebe-Version"] = tubebe_version

    params: dict[str, Any] = {}

    json_record_type: str | Unset = UNSET
    if not isinstance(record_type, Unset):
        json_record_type = record_type

    params["record_type"] = json_record_type

    params["record_id"] = record_id

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/evidence",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EvidenceList | None:
    if response.status_code == 200:
        response_200 = EvidenceList.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EvidenceList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    record_type: ListEvidenceRecordType | Unset = UNSET,
    record_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EvidenceList]:
    """The evidence of your records, or of one record you are a party to

     Without a filter, the evidence your organisation's records got (oldest first). With record_type and
    record_id, the evidence of that record when your organisation is one of its parties: a delivery's
    shipper, carrier or consignee, a verification's verifier or brand, a trace event's recorder or
    custodian. Evidence exists only for records written while evidence anchoring is on for the writing
    organisation.

    Args:
        record_type (ListEvidenceRecordType | Unset):
        record_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EvidenceList]
    """

    kwargs = _get_kwargs(
        record_type=record_type,
        record_id=record_id,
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
    record_type: ListEvidenceRecordType | Unset = UNSET,
    record_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EvidenceList | None:
    """The evidence of your records, or of one record you are a party to

     Without a filter, the evidence your organisation's records got (oldest first). With record_type and
    record_id, the evidence of that record when your organisation is one of its parties: a delivery's
    shipper, carrier or consignee, a verification's verifier or brand, a trace event's recorder or
    custodian. Evidence exists only for records written while evidence anchoring is on for the writing
    organisation.

    Args:
        record_type (ListEvidenceRecordType | Unset):
        record_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EvidenceList
    """

    return sync_detailed(
        client=client,
        record_type=record_type,
        record_id=record_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    record_type: ListEvidenceRecordType | Unset = UNSET,
    record_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> Response[EvidenceList]:
    """The evidence of your records, or of one record you are a party to

     Without a filter, the evidence your organisation's records got (oldest first). With record_type and
    record_id, the evidence of that record when your organisation is one of its parties: a delivery's
    shipper, carrier or consignee, a verification's verifier or brand, a trace event's recorder or
    custodian. Evidence exists only for records written while evidence anchoring is on for the writing
    organisation.

    Args:
        record_type (ListEvidenceRecordType | Unset):
        record_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EvidenceList]
    """

    kwargs = _get_kwargs(
        record_type=record_type,
        record_id=record_id,
        limit=limit,
        cursor=cursor,
        tubebe_version=tubebe_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    record_type: ListEvidenceRecordType | Unset = UNSET,
    record_id: str | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
    tubebe_version: str | Unset = UNSET,
) -> EvidenceList | None:
    """The evidence of your records, or of one record you are a party to

     Without a filter, the evidence your organisation's records got (oldest first). With record_type and
    record_id, the evidence of that record when your organisation is one of its parties: a delivery's
    shipper, carrier or consignee, a verification's verifier or brand, a trace event's recorder or
    custodian. Evidence exists only for records written while evidence anchoring is on for the writing
    organisation.

    Args:
        record_type (ListEvidenceRecordType | Unset):
        record_id (str | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):
        tubebe_version (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EvidenceList
    """

    return (
        await asyncio_detailed(
            client=client,
            record_type=record_type,
            record_id=record_id,
            limit=limit,
            cursor=cursor,
            tubebe_version=tubebe_version,
        )
    ).parsed
