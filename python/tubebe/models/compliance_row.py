# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.compliance_row_deliveries_failed_by_reason import (
        ComplianceRowDeliveriesFailedByReason,
    )
    from ..models.directory_party import DirectoryParty


T = TypeVar("T", bound="ComplianceRow")


@_attrs_define
class ComplianceRow:
    """One consenting participant's compliance figures over the trades its grants cover."""

    grantor: DirectoryParty
    """ An organisation as a shared view shows it: registered business name and Trade Address only (directory data).
    A sole trader's name is withheld (name_withheld true). """
    grant_ids: list[str]
    trades: int
    invoices_issued: int
    etims_validated: int
    etims_rejected: int
    etims_validated_percent: None | str
    """ One decimal, for example "92.5". """
    deliveries_completed: int
    deliveries_code_verified: int
    deliveries_failed: int
    deliveries_failed_by_reason: ComplianceRowDeliveriesFailedByReason
    open_disputes: int | None
    """ Disputes are not tracked yet: always null. """

    def to_dict(self) -> dict[str, Any]:
        grantor = self.grantor.to_dict()

        grant_ids = self.grant_ids

        trades = self.trades

        invoices_issued = self.invoices_issued

        etims_validated = self.etims_validated

        etims_rejected = self.etims_rejected

        etims_validated_percent: None | str
        etims_validated_percent = self.etims_validated_percent

        deliveries_completed = self.deliveries_completed

        deliveries_code_verified = self.deliveries_code_verified

        deliveries_failed = self.deliveries_failed

        deliveries_failed_by_reason = self.deliveries_failed_by_reason.to_dict()

        open_disputes: int | None
        open_disputes = self.open_disputes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "grantor": grantor,
                "grant_ids": grant_ids,
                "trades": trades,
                "invoices_issued": invoices_issued,
                "etims_validated": etims_validated,
                "etims_rejected": etims_rejected,
                "etims_validated_percent": etims_validated_percent,
                "deliveries_completed": deliveries_completed,
                "deliveries_code_verified": deliveries_code_verified,
                "deliveries_failed": deliveries_failed,
                "deliveries_failed_by_reason": deliveries_failed_by_reason,
                "open_disputes": open_disputes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.compliance_row_deliveries_failed_by_reason import (
            ComplianceRowDeliveriesFailedByReason,
        )
        from ..models.directory_party import DirectoryParty

        d = dict(src_dict)
        grantor = DirectoryParty.from_dict(d.pop("grantor"))

        grant_ids = cast(list[str], d.pop("grant_ids"))

        trades = d.pop("trades")

        invoices_issued = d.pop("invoices_issued")

        etims_validated = d.pop("etims_validated")

        etims_rejected = d.pop("etims_rejected")

        def _parse_etims_validated_percent(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        etims_validated_percent = _parse_etims_validated_percent(
            d.pop("etims_validated_percent")
        )

        deliveries_completed = d.pop("deliveries_completed")

        deliveries_code_verified = d.pop("deliveries_code_verified")

        deliveries_failed = d.pop("deliveries_failed")

        deliveries_failed_by_reason = ComplianceRowDeliveriesFailedByReason.from_dict(
            d.pop("deliveries_failed_by_reason")
        )

        def _parse_open_disputes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        open_disputes = _parse_open_disputes(d.pop("open_disputes"))

        compliance_row = cls(
            grantor=grantor,
            grant_ids=grant_ids,
            trades=trades,
            invoices_issued=invoices_issued,
            etims_validated=etims_validated,
            etims_rejected=etims_rejected,
            etims_validated_percent=etims_validated_percent,
            deliveries_completed=deliveries_completed,
            deliveries_code_verified=deliveries_code_verified,
            deliveries_failed=deliveries_failed,
            deliveries_failed_by_reason=deliveries_failed_by_reason,
            open_disputes=open_disputes,
        )

        return compliance_row
