# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="CreditTerms")


@_attrs_define
class CreditTerms:
    """Tubebe's contracted credit terms of your account (ADR-REV-05 section 2a). Set by Tubebe (two people); read-only
    here.

    """

    agreement_ref: str
    """ The participant agreement that contracts them. """
    credit_limit: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    payment_terms_days: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agreement_ref = self.agreement_ref

        credit_limit = self.credit_limit.to_dict()

        payment_terms_days = self.payment_terms_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agreement_ref": agreement_ref,
                "credit_limit": credit_limit,
                "payment_terms_days": payment_terms_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        agreement_ref = d.pop("agreement_ref")

        credit_limit = Money.from_dict(d.pop("credit_limit"))

        payment_terms_days = d.pop("payment_terms_days")

        credit_terms = cls(
            agreement_ref=agreement_ref,
            credit_limit=credit_limit,
            payment_terms_days=payment_terms_days,
        )

        credit_terms.additional_properties = d
        return credit_terms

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
