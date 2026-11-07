# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="SharedComplianceTotalType1")


@_attrs_define
class SharedComplianceTotalType1:
    participants: int
    trades: int
    invoices_issued: int
    etims_validated: int
    etims_rejected: int
    deliveries_completed: int
    deliveries_code_verified: int
    deliveries_failed: int

    def to_dict(self) -> dict[str, Any]:
        participants = self.participants

        trades = self.trades

        invoices_issued = self.invoices_issued

        etims_validated = self.etims_validated

        etims_rejected = self.etims_rejected

        deliveries_completed = self.deliveries_completed

        deliveries_code_verified = self.deliveries_code_verified

        deliveries_failed = self.deliveries_failed

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "participants": participants,
                "trades": trades,
                "invoices_issued": invoices_issued,
                "etims_validated": etims_validated,
                "etims_rejected": etims_rejected,
                "deliveries_completed": deliveries_completed,
                "deliveries_code_verified": deliveries_code_verified,
                "deliveries_failed": deliveries_failed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        participants = d.pop("participants")

        trades = d.pop("trades")

        invoices_issued = d.pop("invoices_issued")

        etims_validated = d.pop("etims_validated")

        etims_rejected = d.pop("etims_rejected")

        deliveries_completed = d.pop("deliveries_completed")

        deliveries_code_verified = d.pop("deliveries_code_verified")

        deliveries_failed = d.pop("deliveries_failed")

        shared_compliance_total_type_1 = cls(
            participants=participants,
            trades=trades,
            invoices_issued=invoices_issued,
            etims_validated=etims_validated,
            etims_rejected=etims_rejected,
            deliveries_completed=deliveries_completed,
            deliveries_code_verified=deliveries_code_verified,
            deliveries_failed=deliveries_failed,
        )

        return shared_compliance_total_type_1
