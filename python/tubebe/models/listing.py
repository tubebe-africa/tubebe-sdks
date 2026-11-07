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
from typing_extensions import Self

from ..models.listing_suspension_reason_code import (
    ListingSuspensionReasonCode,
    check_listing_suspension_reason_code,
)
from ..models.listing_type import ListingType, check_listing_type
from ..models.listing_visibility import ListingVisibility, check_listing_visibility
from ..types import UNSET, Unset

T = TypeVar("T", bound="Listing")


@_attrs_define
class Listing:
    id: str
    object_: Literal["partner_listing"]
    type_: ListingType
    """ The kind of listing. Which types an organisation may create follows its partner roles. """
    visibility: ListingVisibility
    published_revision_id: None | str
    open_revision_id: None | str
    """ The draft, submitted or screening revision, if any. """
    version: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    suspension_reason_code: ListingSuspensionReasonCode | Unset = UNSET
    published_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        type_: str = self.type_

        visibility: str = self.visibility

        published_revision_id: None | str
        published_revision_id = self.published_revision_id

        open_revision_id: None | str
        open_revision_id = self.open_revision_id

        version = self.version

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        suspension_reason_code: str | Unset = UNSET
        if not isinstance(self.suspension_reason_code, Unset):
            suspension_reason_code = self.suspension_reason_code

        published_at: str | Unset = UNSET
        if not isinstance(self.published_at, Unset):
            published_at = self.published_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "type": type_,
                "visibility": visibility,
                "published_revision_id": published_revision_id,
                "open_revision_id": open_revision_id,
                "version": version,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if suspension_reason_code is not UNSET:
            field_dict["suspension_reason_code"] = suspension_reason_code
        if published_at is not UNSET:
            field_dict["published_at"] = published_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["partner_listing"], d.pop("object"))
        if object_ != "partner_listing":
            raise ValueError(
                f"object must match const 'partner_listing', got '{object_}'"
            )

        type_ = check_listing_type(d.pop("type"))

        visibility = check_listing_visibility(d.pop("visibility"))

        def _parse_published_revision_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        published_revision_id = _parse_published_revision_id(
            d.pop("published_revision_id")
        )

        def _parse_open_revision_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        open_revision_id = _parse_open_revision_id(d.pop("open_revision_id"))

        version = d.pop("version")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _suspension_reason_code = d.pop("suspension_reason_code", UNSET)
        suspension_reason_code: ListingSuspensionReasonCode | Unset
        if isinstance(_suspension_reason_code, Unset):
            suspension_reason_code = UNSET
        else:
            suspension_reason_code = check_listing_suspension_reason_code(
                _suspension_reason_code
            )

        _published_at = d.pop("published_at", UNSET)
        published_at: datetime.datetime | Unset
        if isinstance(_published_at, Unset):
            published_at = UNSET
        else:
            published_at = datetime.datetime.fromisoformat(_published_at)

        listing = cls(
            id=id,
            object_=object_,
            type_=type_,
            visibility=visibility,
            published_revision_id=published_revision_id,
            open_revision_id=open_revision_id,
            version=version,
            created_at=created_at,
            updated_at=updated_at,
            suspension_reason_code=suspension_reason_code,
            published_at=published_at,
        )

        return listing
