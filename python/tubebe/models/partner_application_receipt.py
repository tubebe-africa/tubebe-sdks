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

T = TypeVar("T", bound="PartnerApplicationReceipt")


@_attrs_define
class PartnerApplicationReceipt:
    """The same answer for every accepted application, new or not. The reference unlocks nothing."""

    object_: Literal["partner_application_receipt"]
    reference: str
    status: Literal["received"]
    received_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        reference = self.reference

        status = self.status

        received_at = self.received_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "reference": reference,
                "status": status,
                "received_at": received_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["partner_application_receipt"], d.pop("object"))
        if object_ != "partner_application_receipt":
            raise ValueError(
                f"object must match const 'partner_application_receipt', got '{object_}'"
            )

        reference = d.pop("reference")

        status = cast(Literal["received"], d.pop("status"))
        if status != "received":
            raise ValueError(f"status must match const 'received', got '{status}'")

        received_at = datetime.datetime.fromisoformat(d.pop("received_at"))

        partner_application_receipt = cls(
            object_=object_,
            reference=reference,
            status=status,
            received_at=received_at,
        )

        return partner_application_receipt
