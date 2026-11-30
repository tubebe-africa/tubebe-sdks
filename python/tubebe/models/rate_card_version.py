# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rate_card_rules import RateCardRules


T = TypeVar("T", bound="RateCardVersion")


@_attrs_define
class RateCardVersion:
    """A version of a rate card; past versions are read-only."""

    id: str
    object_: Literal["rate_card_version"]
    rate_card_id: str
    version: int
    current: bool
    rules: RateCardRules
    """ The rules of one rate card version, all set by the carrier. Every amount is in KES with at most two decimals
    and never negative. A component that is null (or an empty band list) is not charged. Prices are VAT exclusive:
    VAT at the standard rate is added only when the carrier is VAT-registered. """
    created_by: str
    created_at: datetime.datetime
    notes: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        rate_card_id = self.rate_card_id

        version = self.version

        current = self.current

        rules = self.rules.to_dict()

        created_by = self.created_by

        created_at = self.created_at.isoformat()

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "rate_card_id": rate_card_id,
                "version": version,
                "current": current,
                "rules": rules,
                "created_by": created_by,
                "created_at": created_at,
            }
        )
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rate_card_rules import RateCardRules

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["rate_card_version"], d.pop("object"))
        if object_ != "rate_card_version":
            raise ValueError(
                f"object must match const 'rate_card_version', got '{object_}'"
            )

        rate_card_id = d.pop("rate_card_id")

        version = d.pop("version")

        current = d.pop("current")

        rules = RateCardRules.from_dict(d.pop("rules"))

        created_by = d.pop("created_by")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))

        rate_card_version = cls(
            id=id,
            object_=object_,
            rate_card_id=rate_card_id,
            version=version,
            current=current,
            rules=rules,
            created_by=created_by,
            created_at=created_at,
            notes=notes,
        )

        rate_card_version.additional_properties = d
        return rate_card_version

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
