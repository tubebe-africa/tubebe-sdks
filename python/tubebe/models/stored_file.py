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

from ..models.stored_file_content_type import (
    StoredFileContentType,
    check_stored_file_content_type,
)
from ..models.stored_file_purpose import StoredFilePurpose, check_stored_file_purpose
from ..types import UNSET, Unset

T = TypeVar("T", bound="StoredFile")


@_attrs_define
class StoredFile:
    id: str
    object_: Literal["file"]
    purpose: StoredFilePurpose
    """ A signature is sensitive personal data: stored as an image only, never analysed (DS-021).
    compliance_evidence: a scan of a compliance certificate, cited by a credential. """
    content_type: StoredFileContentType
    size_bytes: int
    sha256: str
    """ Digest of the stored image (as re-encoded); GET .../content returns it in the Digest header. """
    retain_until: datetime.datetime
    """ Erased after this date (DS-023): 7 days after upload until a delivery cites the file, then 24 months after
    that delivery. """
    created_at: datetime.datetime
    delivery_id: None | str | Unset = UNSET
    """ The delivery this file proves, once cited. """
    linked_at: datetime.datetime | None | Unset = UNSET
    erased_at: datetime.datetime | Unset = UNSET
    """ Set once the file passed retention; its content can no longer be read (410). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        purpose: str = self.purpose

        content_type: str = self.content_type

        size_bytes = self.size_bytes

        sha256 = self.sha256

        retain_until = self.retain_until.isoformat()

        created_at = self.created_at.isoformat()

        delivery_id: None | str | Unset
        if isinstance(self.delivery_id, Unset):
            delivery_id = UNSET
        else:
            delivery_id = self.delivery_id

        linked_at: None | str | Unset
        if isinstance(self.linked_at, Unset):
            linked_at = UNSET
        elif isinstance(self.linked_at, datetime.datetime):
            linked_at = self.linked_at.isoformat()
        else:
            linked_at = self.linked_at

        erased_at: str | Unset = UNSET
        if not isinstance(self.erased_at, Unset):
            erased_at = self.erased_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "purpose": purpose,
                "content_type": content_type,
                "size_bytes": size_bytes,
                "sha256": sha256,
                "retain_until": retain_until,
                "created_at": created_at,
            }
        )
        if delivery_id is not UNSET:
            field_dict["delivery_id"] = delivery_id
        if linked_at is not UNSET:
            field_dict["linked_at"] = linked_at
        if erased_at is not UNSET:
            field_dict["erased_at"] = erased_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["file"], d.pop("object"))
        if object_ != "file":
            raise ValueError(f"object must match const 'file', got '{object_}'")

        purpose = check_stored_file_purpose(d.pop("purpose"))

        content_type = check_stored_file_content_type(d.pop("content_type"))

        size_bytes = d.pop("size_bytes")

        sha256 = d.pop("sha256")

        retain_until = datetime.datetime.fromisoformat(d.pop("retain_until"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_delivery_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_id = _parse_delivery_id(d.pop("delivery_id", UNSET))

        def _parse_linked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                linked_at_type_0 = datetime.datetime.fromisoformat(data)

                return linked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        linked_at = _parse_linked_at(d.pop("linked_at", UNSET))

        _erased_at = d.pop("erased_at", UNSET)
        erased_at: datetime.datetime | Unset
        if isinstance(_erased_at, Unset):
            erased_at = UNSET
        else:
            erased_at = datetime.datetime.fromisoformat(_erased_at)

        stored_file = cls(
            id=id,
            object_=object_,
            purpose=purpose,
            content_type=content_type,
            size_bytes=size_bytes,
            sha256=sha256,
            retain_until=retain_until,
            created_at=created_at,
            delivery_id=delivery_id,
            linked_at=linked_at,
            erased_at=erased_at,
        )

        stored_file.additional_properties = d
        return stored_file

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
