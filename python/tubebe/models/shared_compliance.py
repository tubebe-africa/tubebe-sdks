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

from ..models.shared_compliance_total_suppressed_reason_type_1 import (
    SharedComplianceTotalSuppressedReasonType1,
    check_shared_compliance_total_suppressed_reason_type_1,
)
from ..models.shared_compliance_total_suppressed_reason_type_2_type_1 import (
    SharedComplianceTotalSuppressedReasonType2Type1,
    check_shared_compliance_total_suppressed_reason_type_2_type_1,
)
from ..models.shared_compliance_total_suppressed_reason_type_3_type_1 import (
    SharedComplianceTotalSuppressedReasonType3Type1,
    check_shared_compliance_total_suppressed_reason_type_3_type_1,
)

if TYPE_CHECKING:
    from ..models.compliance_row import ComplianceRow
    from ..models.shared_compliance_total_type_1 import SharedComplianceTotalType1


T = TypeVar("T", bound="SharedCompliance")


@_attrs_define
class SharedCompliance:
    """Compliance overview (design B8): one row per consenting participant. A cross-participant total only with at least 5
    participants, none above 50% of the trades and the top two at most 75% (DS-031, DG-12.2; CA-11); otherwise total is
    null and total_suppressed_reason says why. Shared by participants under consent: this view is not a channel for
    statutory demands (CA-2).

    """

    object_: Literal["shared_compliance_overview"]
    as_of: datetime.datetime
    period_from: datetime.datetime | None
    period_to: datetime.datetime | None
    participants: list[ComplianceRow]
    total: None | SharedComplianceTotalType1
    total_suppressed_reason: (
        None
        | SharedComplianceTotalSuppressedReasonType1
        | SharedComplianceTotalSuppressedReasonType2Type1
        | SharedComplianceTotalSuppressedReasonType3Type1
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.shared_compliance_total_type_1 import SharedComplianceTotalType1

        object_ = self.object_

        as_of = self.as_of.isoformat()

        period_from: None | str
        if isinstance(self.period_from, datetime.datetime):
            period_from = self.period_from.isoformat()
        else:
            period_from = self.period_from

        period_to: None | str
        if isinstance(self.period_to, datetime.datetime):
            period_to = self.period_to.isoformat()
        else:
            period_to = self.period_to

        participants = []
        for participants_item_data in self.participants:
            participants_item = participants_item_data.to_dict()
            participants.append(participants_item)

        total: dict[str, Any] | None
        if isinstance(self.total, SharedComplianceTotalType1):
            total = self.total.to_dict()
        else:
            total = self.total

        total_suppressed_reason: None | str
        if (
            isinstance(self.total_suppressed_reason, str)
            or isinstance(self.total_suppressed_reason, str)
            or isinstance(self.total_suppressed_reason, str)
        ):
            total_suppressed_reason = self.total_suppressed_reason
        else:
            total_suppressed_reason = self.total_suppressed_reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "as_of": as_of,
                "period_from": period_from,
                "period_to": period_to,
                "participants": participants,
                "total": total,
                "total_suppressed_reason": total_suppressed_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.compliance_row import ComplianceRow
        from ..models.shared_compliance_total_type_1 import (
            SharedComplianceTotalType1,
        )

        d = dict(src_dict)
        object_ = cast(Literal["shared_compliance_overview"], d.pop("object"))
        if object_ != "shared_compliance_overview":
            raise ValueError(
                f"object must match const 'shared_compliance_overview', got '{object_}'"
            )

        as_of = datetime.datetime.fromisoformat(d.pop("as_of"))

        def _parse_period_from(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_from_type_0 = datetime.datetime.fromisoformat(data)

                return period_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        period_from = _parse_period_from(d.pop("period_from"))

        def _parse_period_to(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                period_to_type_0 = datetime.datetime.fromisoformat(data)

                return period_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        period_to = _parse_period_to(d.pop("period_to"))

        participants = []
        _participants = d.pop("participants")
        for participants_item_data in _participants:
            participants_item = ComplianceRow.from_dict(participants_item_data)

            participants.append(participants_item)

        def _parse_total(data: object) -> None | SharedComplianceTotalType1:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                total_type_1 = SharedComplianceTotalType1.from_dict(data)

                return total_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SharedComplianceTotalType1, data)

        total = _parse_total(d.pop("total"))

        def _parse_total_suppressed_reason(
            data: object,
        ) -> (
            None
            | SharedComplianceTotalSuppressedReasonType1
            | SharedComplianceTotalSuppressedReasonType2Type1
            | SharedComplianceTotalSuppressedReasonType3Type1
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                total_suppressed_reason_type_1 = (
                    check_shared_compliance_total_suppressed_reason_type_1(data)
                )

                return total_suppressed_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                total_suppressed_reason_type_2_type_1 = (
                    check_shared_compliance_total_suppressed_reason_type_2_type_1(data)
                )

                return total_suppressed_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                total_suppressed_reason_type_3_type_1 = (
                    check_shared_compliance_total_suppressed_reason_type_3_type_1(data)
                )

                return total_suppressed_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | SharedComplianceTotalSuppressedReasonType1
                | SharedComplianceTotalSuppressedReasonType2Type1
                | SharedComplianceTotalSuppressedReasonType3Type1,
                data,
            )

        total_suppressed_reason = _parse_total_suppressed_reason(
            d.pop("total_suppressed_reason")
        )

        shared_compliance = cls(
            object_=object_,
            as_of=as_of,
            period_from=period_from,
            period_to=period_to,
            participants=participants,
            total=total,
            total_suppressed_reason=total_suppressed_reason,
        )

        return shared_compliance
