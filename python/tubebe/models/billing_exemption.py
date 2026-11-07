# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.billing_exemption_reason import (
    BillingExemptionReason,
    check_billing_exemption_reason,
)

T = TypeVar("T", bound="BillingExemption")


@_attrs_define
class BillingExemption:
    """Present when the organisation is billing-exempt now: its usage is measured and reconciled like everyone's, but never
    billed (usage records inside the exemption carry billing_exempt). Set and lifted only by Tubebe, as an owner
    decision, audited; an organisation cannot change it. Absent when the organisation is billed normally.

    """

    reason: BillingExemptionReason
    """ synthetic: a Tubebe monitoring organisation; sponsored: use Tubebe sponsors in full; internal: a Tubebe
    organisation. Clients should accept values added later. """
    effective_from: datetime.datetime
    """ Usage from this moment on is exempt. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason: str = self.reason

        effective_from = self.effective_from.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
                "effective_from": effective_from,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reason = check_billing_exemption_reason(d.pop("reason"))

        effective_from = datetime.datetime.fromisoformat(d.pop("effective_from"))

        billing_exemption = cls(
            reason=reason,
            effective_from=effective_from,
        )

        billing_exemption.additional_properties = d
        return billing_exemption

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
