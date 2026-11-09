# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.connection_partner_profile_content_formats_date_format import (
    ConnectionPartnerProfileContentFormatsDateFormat,
    check_connection_partner_profile_content_formats_date_format,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConnectionPartnerProfileContentFormats")


@_attrs_define
class ConnectionPartnerProfileContentFormats:
    time_zone: str | Unset = UNSET
    """ IANA time zone of the partner's dates. """
    date_format: ConnectionPartnerProfileContentFormatsDateFormat | Unset = UNSET
    document_number_prefix: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        time_zone = self.time_zone

        date_format: str | Unset = UNSET
        if not isinstance(self.date_format, Unset):
            date_format = self.date_format

        document_number_prefix = self.document_number_prefix

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if time_zone is not UNSET:
            field_dict["time_zone"] = time_zone
        if date_format is not UNSET:
            field_dict["date_format"] = date_format
        if document_number_prefix is not UNSET:
            field_dict["document_number_prefix"] = document_number_prefix

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        time_zone = d.pop("time_zone", UNSET)

        _date_format = d.pop("date_format", UNSET)
        date_format: ConnectionPartnerProfileContentFormatsDateFormat | Unset
        if isinstance(_date_format, Unset):
            date_format = UNSET
        else:
            date_format = check_connection_partner_profile_content_formats_date_format(
                _date_format
            )

        document_number_prefix = d.pop("document_number_prefix", UNSET)

        connection_partner_profile_content_formats = cls(
            time_zone=time_zone,
            date_format=date_format,
            document_number_prefix=document_number_prefix,
        )

        return connection_partner_profile_content_formats
