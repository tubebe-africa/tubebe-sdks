# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.funding_method import FundingMethod, check_funding_method
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.billing_connector_quantities import BillingConnectorQuantities
    from ..models.money import Money


T = TypeVar("T", bound="BillingDocumentLine")


@_attrs_define
class BillingDocumentLine:
    """One charge on the document, with its trade and milestone."""

    line_no: int
    charge_id: str
    meter_contract_id: str
    milestone: str
    charge_subject: str
    """ What was charged: the trade (trd_), shipment, delivery, invoice or period subject. """
    trade_id: None | str
    occurred_at: datetime.datetime
    quantity: str
    funding_method: FundingMethod
    """ How a fee is paid: it selects the rate row in the approved price version. Clients must tolerate new values.
    """
    sku: str
    unit_rate: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    net: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    tax: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    connections: BillingConnectorQuantities | Unset = UNSET
    """ On a connector add-on line (TB-CONN-CNX-001) billed by active connections: the order form's quantity, the
    most connections active on any one EAT day of the month (a paused or disabled connection is not active), the
    plan's inclusion and the billed quantity, min(contracted, active_peak) less the inclusion, never below 0. Absent
    on every other line, and while billing by active connections is not switched on for you. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        line_no = self.line_no

        charge_id = self.charge_id

        meter_contract_id = self.meter_contract_id

        milestone = self.milestone

        charge_subject = self.charge_subject

        trade_id: None | str
        trade_id = self.trade_id

        occurred_at = self.occurred_at.isoformat()

        quantity = self.quantity

        funding_method: str = self.funding_method

        sku = self.sku

        unit_rate = self.unit_rate.to_dict()

        net = self.net.to_dict()

        tax = self.tax.to_dict()

        amount = self.amount.to_dict()

        connections: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connections, Unset):
            connections = self.connections.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "line_no": line_no,
                "charge_id": charge_id,
                "meter_contract_id": meter_contract_id,
                "milestone": milestone,
                "charge_subject": charge_subject,
                "trade_id": trade_id,
                "occurred_at": occurred_at,
                "quantity": quantity,
                "funding_method": funding_method,
                "sku": sku,
                "unit_rate": unit_rate,
                "net": net,
                "tax": tax,
                "amount": amount,
            }
        )
        if connections is not UNSET:
            field_dict["connections"] = connections

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.billing_connector_quantities import (
            BillingConnectorQuantities,
        )
        from ..models.money import Money

        d = dict(src_dict)
        line_no = d.pop("line_no")

        charge_id = d.pop("charge_id")

        meter_contract_id = d.pop("meter_contract_id")

        milestone = d.pop("milestone")

        charge_subject = d.pop("charge_subject")

        def _parse_trade_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trade_id = _parse_trade_id(d.pop("trade_id"))

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        quantity = d.pop("quantity")

        funding_method = check_funding_method(d.pop("funding_method"))

        sku = d.pop("sku")

        unit_rate = Money.from_dict(d.pop("unit_rate"))

        net = Money.from_dict(d.pop("net"))

        tax = Money.from_dict(d.pop("tax"))

        amount = Money.from_dict(d.pop("amount"))

        _connections = d.pop("connections", UNSET)
        connections: BillingConnectorQuantities | Unset
        if isinstance(_connections, Unset):
            connections = UNSET
        else:
            connections = BillingConnectorQuantities.from_dict(_connections)

        billing_document_line = cls(
            line_no=line_no,
            charge_id=charge_id,
            meter_contract_id=meter_contract_id,
            milestone=milestone,
            charge_subject=charge_subject,
            trade_id=trade_id,
            occurred_at=occurred_at,
            quantity=quantity,
            funding_method=funding_method,
            sku=sku,
            unit_rate=unit_rate,
            net=net,
            tax=tax,
            amount=amount,
            connections=connections,
        )

        billing_document_line.additional_properties = d
        return billing_document_line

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
