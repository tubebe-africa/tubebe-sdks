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
from typing_extensions import Self

from ..models.shared_delivery_summary_status import (
    SharedDeliverySummaryStatus,
    check_shared_delivery_summary_status,
)

if TYPE_CHECKING:
    from ..models.shared_delivery_summary_lines_item import (
        SharedDeliverySummaryLinesItem,
    )


T = TypeVar("T", bound="SharedDeliverySummary")


@_attrs_define
class SharedDeliverySummary:
    """Delivery proof (ePOD) summary: outcome, when, quantities received per line of the covered trades, "delivery code
    verified" and "within the delivery area". Never the receiver's name, signature, photos, GPS point or notes.

    """

    id: str
    object_: Literal["shared_delivery_summary"]
    status: SharedDeliverySummaryStatus
    delivered_at: datetime.datetime
    delivery_code_verified: bool | None
    within_delivery_area: bool | None
    failure_reason: None | str
    lines: list[SharedDeliverySummaryLinesItem]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        status: str = self.status

        delivered_at = self.delivered_at.isoformat()

        delivery_code_verified: bool | None
        delivery_code_verified = self.delivery_code_verified

        within_delivery_area: bool | None
        within_delivery_area = self.within_delivery_area

        failure_reason: None | str
        failure_reason = self.failure_reason

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "object": object_,
                "status": status,
                "delivered_at": delivered_at,
                "delivery_code_verified": delivery_code_verified,
                "within_delivery_area": within_delivery_area,
                "failure_reason": failure_reason,
                "lines": lines,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_delivery_summary_lines_item import (
            SharedDeliverySummaryLinesItem,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["shared_delivery_summary"], d.pop("object"))
        if object_ != "shared_delivery_summary":
            raise ValueError(
                f"object must match const 'shared_delivery_summary', got '{object_}'"
            )

        status = check_shared_delivery_summary_status(d.pop("status"))

        delivered_at = datetime.datetime.fromisoformat(d.pop("delivered_at"))

        def _parse_delivery_code_verified(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        delivery_code_verified = _parse_delivery_code_verified(
            d.pop("delivery_code_verified")
        )

        def _parse_within_delivery_area(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        within_delivery_area = _parse_within_delivery_area(
            d.pop("within_delivery_area")
        )

        def _parse_failure_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        failure_reason = _parse_failure_reason(d.pop("failure_reason"))

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = SharedDeliverySummaryLinesItem.from_dict(lines_item_data)

            lines.append(lines_item)

        shared_delivery_summary = cls(
            id=id,
            object_=object_,
            status=status,
            delivered_at=delivered_at,
            delivery_code_verified=delivery_code_verified,
            within_delivery_area=within_delivery_area,
            failure_reason=failure_reason,
            lines=lines,
        )

        return shared_delivery_summary
