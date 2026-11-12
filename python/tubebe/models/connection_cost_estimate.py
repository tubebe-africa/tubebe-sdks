# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connection_cost_estimate_reason_type_1 import (
    ConnectionCostEstimateReasonType1,
    check_connection_cost_estimate_reason_type_1,
)
from ..models.connection_cost_estimate_reason_type_2_type_1 import (
    ConnectionCostEstimateReasonType2Type1,
    check_connection_cost_estimate_reason_type_2_type_1,
)
from ..models.connection_cost_estimate_reason_type_3_type_1 import (
    ConnectionCostEstimateReasonType3Type1,
    check_connection_cost_estimate_reason_type_3_type_1,
)
from ..models.connection_cost_estimate_status import (
    ConnectionCostEstimateStatus,
    check_connection_cost_estimate_status,
)

if TYPE_CHECKING:
    from ..models.connection_cost_estimate_lines_item import (
        ConnectionCostEstimateLinesItem,
    )
    from ..models.money import Money


T = TypeVar("T", bound="ConnectionCostEstimate")


@_attrs_define
class ConnectionCostEstimate:
    """An estimate, not an invoice: your organisation's Connect usage this month priced by the price version in force for
    your plan, to date and projected to the month's end. Priced only by Tubebe's rating engine; when no price is in
    force the status is unavailable and no amount is given. Your invoice in Billing is what you pay.

    """

    status: ConnectionCostEstimateStatus
    reason: (
        ConnectionCostEstimateReasonType1
        | ConnectionCostEstimateReasonType2Type1
        | ConnectionCostEstimateReasonType3Type1
        | None
    )
    """ Why there is no estimate. """
    as_of: datetime.datetime
    plan: None | str
    price_version_id: None | str
    """ The price version that priced it. """
    tax_mode: None | str
    """ exclusive: the amounts are before tax. """
    lines: list[ConnectionCostEstimateLinesItem]
    usage_to_date: Money | None
    """ The usage-driven part (API calls): what a spending cap compares with. """
    usage_projected: Money | None
    total_to_date: Money | None
    total_projected: Money | None
    basis: str
    """ What the estimate is, in words. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        status: str = self.status

        reason: None | str
        if (
            isinstance(self.reason, str)
            or isinstance(self.reason, str)
            or isinstance(self.reason, str)
        ):
            reason = self.reason
        else:
            reason = self.reason

        as_of = self.as_of.isoformat()

        plan: None | str
        plan = self.plan

        price_version_id: None | str
        price_version_id = self.price_version_id

        tax_mode: None | str
        tax_mode = self.tax_mode

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        usage_to_date: dict[str, Any] | None
        if isinstance(self.usage_to_date, Money):
            usage_to_date = self.usage_to_date.to_dict()
        else:
            usage_to_date = self.usage_to_date

        usage_projected: dict[str, Any] | None
        if isinstance(self.usage_projected, Money):
            usage_projected = self.usage_projected.to_dict()
        else:
            usage_projected = self.usage_projected

        total_to_date: dict[str, Any] | None
        if isinstance(self.total_to_date, Money):
            total_to_date = self.total_to_date.to_dict()
        else:
            total_to_date = self.total_to_date

        total_projected: dict[str, Any] | None
        if isinstance(self.total_projected, Money):
            total_projected = self.total_projected.to_dict()
        else:
            total_projected = self.total_projected

        basis = self.basis

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "reason": reason,
                "as_of": as_of,
                "plan": plan,
                "price_version_id": price_version_id,
                "tax_mode": tax_mode,
                "lines": lines,
                "usage_to_date": usage_to_date,
                "usage_projected": usage_projected,
                "total_to_date": total_to_date,
                "total_projected": total_projected,
                "basis": basis,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_cost_estimate_lines_item import (
            ConnectionCostEstimateLinesItem,
        )
        from ..models.money import Money

        d = dict(src_dict)
        status = check_connection_cost_estimate_status(d.pop("status"))

        def _parse_reason(
            data: object,
        ) -> (
            ConnectionCostEstimateReasonType1
            | ConnectionCostEstimateReasonType2Type1
            | ConnectionCostEstimateReasonType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_1 = check_connection_cost_estimate_reason_type_1(data)

                return reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_2_type_1 = (
                    check_connection_cost_estimate_reason_type_2_type_1(data)
                )

                return reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reason_type_3_type_1 = (
                    check_connection_cost_estimate_reason_type_3_type_1(data)
                )

                return reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ConnectionCostEstimateReasonType1
                | ConnectionCostEstimateReasonType2Type1
                | ConnectionCostEstimateReasonType3Type1
                | None,
                data,
            )

        reason = _parse_reason(d.pop("reason"))

        as_of = datetime.datetime.fromisoformat(d.pop("as_of"))

        def _parse_plan(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        plan = _parse_plan(d.pop("plan"))

        def _parse_price_version_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        price_version_id = _parse_price_version_id(d.pop("price_version_id"))

        def _parse_tax_mode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tax_mode = _parse_tax_mode(d.pop("tax_mode"))

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = ConnectionCostEstimateLinesItem.from_dict(lines_item_data)

            lines.append(lines_item)

        def _parse_usage_to_date(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                usage_to_date_type_0 = Money.from_dict(data)

                return usage_to_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        usage_to_date = _parse_usage_to_date(d.pop("usage_to_date"))

        def _parse_usage_projected(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                usage_projected_type_0 = Money.from_dict(data)

                return usage_projected_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        usage_projected = _parse_usage_projected(d.pop("usage_projected"))

        def _parse_total_to_date(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                total_to_date_type_0 = Money.from_dict(data)

                return total_to_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        total_to_date = _parse_total_to_date(d.pop("total_to_date"))

        def _parse_total_projected(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                total_projected_type_0 = Money.from_dict(data)

                return total_projected_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        total_projected = _parse_total_projected(d.pop("total_projected"))

        basis = d.pop("basis")

        connection_cost_estimate = cls(
            status=status,
            reason=reason,
            as_of=as_of,
            plan=plan,
            price_version_id=price_version_id,
            tax_mode=tax_mode,
            lines=lines,
            usage_to_date=usage_to_date,
            usage_projected=usage_projected,
            total_to_date=total_to_date,
            total_projected=total_projected,
            basis=basis,
        )

        connection_cost_estimate.additional_properties = d
        return connection_cost_estimate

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
