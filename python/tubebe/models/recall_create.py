# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.recall_create_reason import RecallCreateReason, check_recall_create_reason

T = TypeVar("T", bound="RecallCreate")


@_attrs_define
class RecallCreate:
    product_id: str
    """ One of your own products, with a GTIN registered to you or to no one (the recall then registers it to you).
    """
    batches: list[str]
    """ For a health product, GS1 AI (10) values (1 to 20 characters of set 82); otherwise 1 to 50 characters. None
    may be under another active recall. """
    reason: RecallCreateReason
    message: str

    def to_dict(self) -> dict[str, Any]:
        product_id = self.product_id

        batches = self.batches

        reason: str = self.reason

        message = self.message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "product_id": product_id,
                "batches": batches,
                "reason": reason,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        product_id = d.pop("product_id")

        batches = cast(list[str], d.pop("batches"))

        reason = check_recall_create_reason(d.pop("reason"))

        message = d.pop("message")

        recall_create = cls(
            product_id=product_id,
            batches=batches,
            reason=reason,
            message=message,
        )

        return recall_create
