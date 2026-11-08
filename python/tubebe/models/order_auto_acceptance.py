# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.order_auto_acceptance_status import (
    OrderAutoAcceptanceStatus,
    check_order_auto_acceptance_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="OrderAutoAcceptance")


@_attrs_define
class OrderAutoAcceptance:
    """Present when the supplier's trading terms accept orders automatically. pending: the Order Orchestrator will accept
    the order in full on the supplier's behalf within seconds (order.accepted). accepted: it did. held: the order was
    left for the supplier to answer; reasons say why and are shown to the supplier only.

    """

    status: OrderAutoAcceptanceStatus
    reasons: list[str] | Unset = UNSET
    """ Supplier only. unpriced_lines, above_auto_accept_limit, auto_accept_off, account_restricted,
    insufficient_stock, unit_not_stocked, coverage_required (fee_coverage_enforce found no coverage of the
    acceptance fee), stock_of_record_external (the outlet to reserve at is managed by an external system, which
    allocates the stock itself), stock_authority_switching (that outlet's stock of record is being switched). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        reasons: list[str] | Unset = UNSET
        if not isinstance(self.reasons, Unset):
            reasons = self.reasons

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if reasons is not UNSET:
            field_dict["reasons"] = reasons

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        status = check_order_auto_acceptance_status(d.pop("status"))

        reasons = cast(list[str], d.pop("reasons", UNSET))

        order_auto_acceptance = cls(
            status=status,
            reasons=reasons,
        )

        order_auto_acceptance.additional_properties = d
        return order_auto_acceptance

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
