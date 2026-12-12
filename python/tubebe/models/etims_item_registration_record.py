# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.etims_item_registration_record_kind import (
    EtimsItemRegistrationRecordKind,
    check_etims_item_registration_record_kind,
)
from ..models.etims_item_registration_record_mode import (
    EtimsItemRegistrationRecordMode,
    check_etims_item_registration_record_mode,
)

T = TypeVar("T", bound="EtimsItemRegistrationRecord")


@_attrs_define
class EtimsItemRegistrationRecord:
    """The recorded registration of the product (the latest), with KRA's answer."""

    id: str
    kind: EtimsItemRegistrationRecordKind
    """ self_service: registered by your organisation (one action); operator: by a Tubebe operator with a second
    person's approval. """
    mode: EtimsItemRegistrationRecordMode
    """ Who answered: Tubebe's simulated KRA, or KRA's sandbox. """
    kra_result_code: None | str
    """ KRA's result code (000); null for a registration recorded before KRA was called (simulated item codes). """
    kra_result_message: None | str
    registered_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind: str = self.kind

        mode: str = self.mode

        kra_result_code: None | str
        kra_result_code = self.kra_result_code

        kra_result_message: None | str
        kra_result_message = self.kra_result_message

        registered_at = self.registered_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "mode": mode,
                "kra_result_code": kra_result_code,
                "kra_result_message": kra_result_message,
                "registered_at": registered_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        kind = check_etims_item_registration_record_kind(d.pop("kind"))

        mode = check_etims_item_registration_record_mode(d.pop("mode"))

        def _parse_kra_result_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        kra_result_code = _parse_kra_result_code(d.pop("kra_result_code"))

        def _parse_kra_result_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        kra_result_message = _parse_kra_result_message(d.pop("kra_result_message"))

        registered_at = datetime.datetime.fromisoformat(d.pop("registered_at"))

        etims_item_registration_record = cls(
            id=id,
            kind=kind,
            mode=mode,
            kra_result_code=kra_result_code,
            kra_result_message=kra_result_message,
            registered_at=registered_at,
        )

        etims_item_registration_record.additional_properties = d
        return etims_item_registration_record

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
