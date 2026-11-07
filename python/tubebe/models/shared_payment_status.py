# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="SharedPaymentStatus")


@_attrs_define
class SharedPaymentStatus:
    """Payment status (opt-in package). Never destinations, payer contacts, checkout links or provider references."""

    payment_status: str
    amount_due: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    amount_confirmed: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    evidence_tier: None | str
    settled_at: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        payment_status = self.payment_status

        amount_due = self.amount_due.to_dict()

        amount_confirmed = self.amount_confirmed.to_dict()

        evidence_tier: None | str
        evidence_tier = self.evidence_tier

        settled_at: None | str
        if isinstance(self.settled_at, datetime.datetime):
            settled_at = self.settled_at.isoformat()
        else:
            settled_at = self.settled_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "payment_status": payment_status,
                "amount_due": amount_due,
                "amount_confirmed": amount_confirmed,
                "evidence_tier": evidence_tier,
                "settled_at": settled_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        payment_status = d.pop("payment_status")

        amount_due = Money.from_dict(d.pop("amount_due"))

        amount_confirmed = Money.from_dict(d.pop("amount_confirmed"))

        def _parse_evidence_tier(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        evidence_tier = _parse_evidence_tier(d.pop("evidence_tier"))

        def _parse_settled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                settled_at_type_0 = datetime.datetime.fromisoformat(data)

                return settled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        settled_at = _parse_settled_at(d.pop("settled_at"))

        shared_payment_status = cls(
            payment_status=payment_status,
            amount_due=amount_due,
            amount_confirmed=amount_confirmed,
            evidence_tier=evidence_tier,
            settled_at=settled_at,
        )

        return shared_payment_status
