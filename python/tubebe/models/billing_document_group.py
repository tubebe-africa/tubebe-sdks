# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.billing_document_group_tax_mode import (
    BillingDocumentGroupTaxMode,
    check_billing_document_group_tax_mode,
)
from ..models.funding_method import FundingMethod, check_funding_method

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="BillingDocumentGroup")


@_attrs_define
class BillingDocumentGroup:
    """The charges of one fee at one rate (one line of the invoice)."""

    sku: str
    meter_contract_id: str
    milestone: str
    funding_method: FundingMethod
    """ How a fee is paid (ADR-REV-02): it selects the rate row in the approved price version. Clients must tolerate
    new values. """
    tax_mode: BillingDocumentGroupTaxMode
    unit_rate: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    quantity: str
    charge_count: int
    net: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sku = self.sku

        meter_contract_id = self.meter_contract_id

        milestone = self.milestone

        funding_method: str = self.funding_method

        tax_mode: str = self.tax_mode

        unit_rate = self.unit_rate.to_dict()

        quantity = self.quantity

        charge_count = self.charge_count

        net = self.net.to_dict()

        tax = self.tax.to_dict()

        amount = self.amount.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sku": sku,
                "meter_contract_id": meter_contract_id,
                "milestone": milestone,
                "funding_method": funding_method,
                "tax_mode": tax_mode,
                "unit_rate": unit_rate,
                "quantity": quantity,
                "charge_count": charge_count,
                "net": net,
                "tax": tax,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        sku = d.pop("sku")

        meter_contract_id = d.pop("meter_contract_id")

        milestone = d.pop("milestone")

        funding_method = check_funding_method(d.pop("funding_method"))

        tax_mode = check_billing_document_group_tax_mode(d.pop("tax_mode"))

        unit_rate = Money.from_dict(d.pop("unit_rate"))

        quantity = d.pop("quantity")

        charge_count = d.pop("charge_count")

        net = Money.from_dict(d.pop("net"))

        tax = Money.from_dict(d.pop("tax"))

        amount = Money.from_dict(d.pop("amount"))

        billing_document_group = cls(
            sku=sku,
            meter_contract_id=meter_contract_id,
            milestone=milestone,
            funding_method=funding_method,
            tax_mode=tax_mode,
            unit_rate=unit_rate,
            quantity=quantity,
            charge_count=charge_count,
            net=net,
            tax=tax,
            amount=amount,
        )

        billing_document_group.additional_properties = d
        return billing_document_group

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
