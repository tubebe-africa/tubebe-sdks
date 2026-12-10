# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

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

if TYPE_CHECKING:
    from ..models.recall_notice import RecallNotice
    from ..models.recall_quarantine_movements_item import RecallQuarantineMovementsItem


T = TypeVar("T", bound="RecallQuarantine")


@_attrs_define
class RecallQuarantine:
    object_: Literal["recall_quarantine"]
    notice: RecallNotice
    """ A recall of a batch your organisation handled (held, bought, sold, shipped, carried, checked or dispensed).
    It is the critical Control Tower alert recall_notice until a person acknowledges it and, while you still hold
    unquarantined stock of the batch, after. Withdrawn when the brand owner withdraws the recall. """
    movements: list[RecallQuarantineMovementsItem]
    """ The quarantine stock movements recorded now (none when everything was already quarantined). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        notice = self.notice.to_dict()

        movements = []
        for movements_item_data in self.movements:
            movements_item = movements_item_data.to_dict()
            movements.append(movements_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "notice": notice,
                "movements": movements,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recall_notice import RecallNotice
        from ..models.recall_quarantine_movements_item import (
            RecallQuarantineMovementsItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["recall_quarantine"], d.pop("object"))
        if object_ != "recall_quarantine":
            raise ValueError(
                f"object must match const 'recall_quarantine', got '{object_}'"
            )

        notice = RecallNotice.from_dict(d.pop("notice"))

        movements = []
        _movements = d.pop("movements")
        for movements_item_data in _movements:
            movements_item = RecallQuarantineMovementsItem.from_dict(
                movements_item_data
            )

            movements.append(movements_item)

        recall_quarantine = cls(
            object_=object_,
            notice=notice,
            movements=movements,
        )

        recall_quarantine.additional_properties = d
        return recall_quarantine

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
