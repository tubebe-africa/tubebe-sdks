# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.evidence_cosigner import EvidenceCosigner


T = TypeVar("T", bound="EvidenceCheckpoint")


@_attrs_define
class EvidenceCheckpoint:
    """The log checkpoint that includes the record's evidence, with the receipt that proves the inclusion."""

    tree_size: int
    issued_at: datetime.datetime
    cosignatures: list[EvidenceCosigner]
    batch_state: None | str
    """ The state of the time-stamping batch of the checkpoint (queued, submitted, included, finality_confirmed,
    retrying, temporarily_unavailable, quarantined). """
    receipt_key_id: str
    receipt_issued_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tree_size = self.tree_size

        issued_at = self.issued_at.isoformat()

        cosignatures = []
        for cosignatures_item_data in self.cosignatures:
            cosignatures_item = cosignatures_item_data.to_dict()
            cosignatures.append(cosignatures_item)

        batch_state: None | str
        batch_state = self.batch_state

        receipt_key_id = self.receipt_key_id

        receipt_issued_at = self.receipt_issued_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tree_size": tree_size,
                "issued_at": issued_at,
                "cosignatures": cosignatures,
                "batch_state": batch_state,
                "receipt_key_id": receipt_key_id,
                "receipt_issued_at": receipt_issued_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.evidence_cosigner import EvidenceCosigner

        d = dict(src_dict)
        tree_size = d.pop("tree_size")

        issued_at = datetime.datetime.fromisoformat(d.pop("issued_at"))

        cosignatures = []
        _cosignatures = d.pop("cosignatures")
        for cosignatures_item_data in _cosignatures:
            cosignatures_item = EvidenceCosigner.from_dict(cosignatures_item_data)

            cosignatures.append(cosignatures_item)

        def _parse_batch_state(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        batch_state = _parse_batch_state(d.pop("batch_state"))

        receipt_key_id = d.pop("receipt_key_id")

        receipt_issued_at = datetime.datetime.fromisoformat(d.pop("receipt_issued_at"))

        evidence_checkpoint = cls(
            tree_size=tree_size,
            issued_at=issued_at,
            cosignatures=cosignatures,
            batch_state=batch_state,
            receipt_key_id=receipt_key_id,
            receipt_issued_at=receipt_issued_at,
        )

        evidence_checkpoint.additional_properties = d
        return evidence_checkpoint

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
