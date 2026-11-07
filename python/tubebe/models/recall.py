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

from ..models.recall_reason import RecallReason, check_recall_reason
from ..models.recall_status import RecallStatus, check_recall_status
from ..types import UNSET, Unset

T = TypeVar("T", bound="Recall")


@_attrs_define
class Recall:
    """A batch recall by the brand owner of a GTIN, readable by every participant. While active, every verification of a
    pack of a recalled batch is invalid (do_not_use, reason recalled), order and despatch lines naming the batch are
    refused, and stock movements that keep it in circulation raise a recalled_batch inventory exception. Withdrawn:
    issued in error; the batches are no longer recalled.

    """

    id: str
    object_: Literal["recall"]
    brand_id: str
    """ The brand owner that issued it (the organisation the GTIN is registered to on Tubebe). """
    gtin: str
    """ GTIN-14. """
    batches: list[str]
    """ The recalled batches (lots). """
    reason: RecallReason
    message: str
    """ What holders must do (quarantine, return, destroy). Read by every participant. """
    status: RecallStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    product_id: str | Unset = UNSET
    """ The brand owner's own product record; shown to the brand owner only. """
    withdrawal_note: None | str | Unset = UNSET
    withdrawn_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        brand_id = self.brand_id

        gtin = self.gtin

        batches = self.batches

        reason: str = self.reason

        message = self.message

        status: str = self.status

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        product_id = self.product_id

        withdrawal_note: None | str | Unset
        if isinstance(self.withdrawal_note, Unset):
            withdrawal_note = UNSET
        else:
            withdrawal_note = self.withdrawal_note

        withdrawn_at: None | str | Unset
        if isinstance(self.withdrawn_at, Unset):
            withdrawn_at = UNSET
        elif isinstance(self.withdrawn_at, datetime.datetime):
            withdrawn_at = self.withdrawn_at.isoformat()
        else:
            withdrawn_at = self.withdrawn_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "brand_id": brand_id,
                "gtin": gtin,
                "batches": batches,
                "reason": reason,
                "message": message,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if withdrawal_note is not UNSET:
            field_dict["withdrawal_note"] = withdrawal_note
        if withdrawn_at is not UNSET:
            field_dict["withdrawn_at"] = withdrawn_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["recall"], d.pop("object"))
        if object_ != "recall":
            raise ValueError(f"object must match const 'recall', got '{object_}'")

        brand_id = d.pop("brand_id")

        gtin = d.pop("gtin")

        batches = cast(list[str], d.pop("batches"))

        reason = check_recall_reason(d.pop("reason"))

        message = d.pop("message")

        status = check_recall_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        product_id = d.pop("product_id", UNSET)

        def _parse_withdrawal_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        withdrawal_note = _parse_withdrawal_note(d.pop("withdrawal_note", UNSET))

        def _parse_withdrawn_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                withdrawn_at_type_0 = datetime.datetime.fromisoformat(data)

                return withdrawn_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        withdrawn_at = _parse_withdrawn_at(d.pop("withdrawn_at", UNSET))

        recall = cls(
            id=id,
            object_=object_,
            brand_id=brand_id,
            gtin=gtin,
            batches=batches,
            reason=reason,
            message=message,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            product_id=product_id,
            withdrawal_note=withdrawal_note,
            withdrawn_at=withdrawn_at,
        )

        recall.additional_properties = d
        return recall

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
