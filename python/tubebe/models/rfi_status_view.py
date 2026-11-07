# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.rfi_status import RfiStatus, check_rfi_status

T = TypeVar("T", bound="RfiStatusView")


@_attrs_define
class RfiStatusView:
    object_: Literal["rfi_status"]
    rfi_id: str
    status: RfiStatus
    """ sent, opened (the link was opened), in_progress (an answer saved), submitted, then the quote's steps:
    quoted, quote_sent, accepted, declined. expired: the deadline passed before submission (Tubebe can send the link
    again); revoked: Tubebe withdrew it. draft is reserved (not used today). """
    editable: bool
    expires_at: datetime.datetime
    submitted_at: datetime.datetime | None
    submission_id: None | str
    quote: None
    """ Reserved for the quote to accept (the pricing lane's quote API, docs/architecture/network-join/rfi.md
    section 7): null until it exists. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        rfi_id = self.rfi_id

        status: str = self.status

        editable = self.editable

        expires_at = self.expires_at.isoformat()

        submitted_at: None | str
        if isinstance(self.submitted_at, datetime.datetime):
            submitted_at = self.submitted_at.isoformat()
        else:
            submitted_at = self.submitted_at

        submission_id: None | str
        submission_id = self.submission_id

        quote = self.quote

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "rfi_id": rfi_id,
                "status": status,
                "editable": editable,
                "expires_at": expires_at,
                "submitted_at": submitted_at,
                "submission_id": submission_id,
                "quote": quote,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["rfi_status"], d.pop("object"))
        if object_ != "rfi_status":
            raise ValueError(f"object must match const 'rfi_status', got '{object_}'")

        rfi_id = d.pop("rfi_id")

        status = check_rfi_status(d.pop("status"))

        editable = d.pop("editable")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        def _parse_submitted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                submitted_at_type_0 = datetime.datetime.fromisoformat(data)

                return submitted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        submitted_at = _parse_submitted_at(d.pop("submitted_at"))

        def _parse_submission_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        submission_id = _parse_submission_id(d.pop("submission_id"))

        quote = d.pop("quote")

        rfi_status_view = cls(
            object_=object_,
            rfi_id=rfi_id,
            status=status,
            editable=editable,
            expires_at=expires_at,
            submitted_at=submitted_at,
            submission_id=submission_id,
            quote=quote,
        )

        rfi_status_view.additional_properties = d
        return rfi_status_view

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
