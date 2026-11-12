# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connection_cost_estimate_lines_item_key import (
    ConnectionCostEstimateLinesItemKey,
    check_connection_cost_estimate_lines_item_key,
)

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="ConnectionCostEstimateLinesItem")


@_attrs_define
class ConnectionCostEstimateLinesItem:
    key: ConnectionCostEstimateLinesItemKey
    sku: str
    meter_contract_id: str
    priced: bool
    """ False when the price version has no price for your plan and funding method: the amount is then zero. """
    quantity_to_date: int
    """ API calls counted so far (a connector's own sync not counted when your plan says so), or the connections on
    your order form. """
    quantity_projected: int
    amount_to_date: Money | None
    amount_projected: Money | None
    funding_method: None | str
    unit_rate: Money | None
    rate_per_quantity: None | str
    """ The unit rate is per this many units. """
    included_quantity: None | str
    """ Included in your plan each month before the rate applies. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        key: str = self.key

        sku = self.sku

        meter_contract_id = self.meter_contract_id

        priced = self.priced

        quantity_to_date = self.quantity_to_date

        quantity_projected = self.quantity_projected

        amount_to_date: dict[str, Any] | None
        if isinstance(self.amount_to_date, Money):
            amount_to_date = self.amount_to_date.to_dict()
        else:
            amount_to_date = self.amount_to_date

        amount_projected: dict[str, Any] | None
        if isinstance(self.amount_projected, Money):
            amount_projected = self.amount_projected.to_dict()
        else:
            amount_projected = self.amount_projected

        funding_method: None | str
        funding_method = self.funding_method

        unit_rate: dict[str, Any] | None
        if isinstance(self.unit_rate, Money):
            unit_rate = self.unit_rate.to_dict()
        else:
            unit_rate = self.unit_rate

        rate_per_quantity: None | str
        rate_per_quantity = self.rate_per_quantity

        included_quantity: None | str
        included_quantity = self.included_quantity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "sku": sku,
                "meter_contract_id": meter_contract_id,
                "priced": priced,
                "quantity_to_date": quantity_to_date,
                "quantity_projected": quantity_projected,
                "amount_to_date": amount_to_date,
                "amount_projected": amount_projected,
                "funding_method": funding_method,
                "unit_rate": unit_rate,
                "rate_per_quantity": rate_per_quantity,
                "included_quantity": included_quantity,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        key = check_connection_cost_estimate_lines_item_key(d.pop("key"))

        sku = d.pop("sku")

        meter_contract_id = d.pop("meter_contract_id")

        priced = d.pop("priced")

        quantity_to_date = d.pop("quantity_to_date")

        quantity_projected = d.pop("quantity_projected")

        def _parse_amount_to_date(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                amount_to_date_type_0 = Money.from_dict(data)

                return amount_to_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        amount_to_date = _parse_amount_to_date(d.pop("amount_to_date"))

        def _parse_amount_projected(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                amount_projected_type_0 = Money.from_dict(data)

                return amount_projected_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        amount_projected = _parse_amount_projected(d.pop("amount_projected"))

        def _parse_funding_method(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        funding_method = _parse_funding_method(d.pop("funding_method"))

        def _parse_unit_rate(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unit_rate_type_0 = Money.from_dict(data)

                return unit_rate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        unit_rate = _parse_unit_rate(d.pop("unit_rate"))

        def _parse_rate_per_quantity(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        rate_per_quantity = _parse_rate_per_quantity(d.pop("rate_per_quantity"))

        def _parse_included_quantity(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        included_quantity = _parse_included_quantity(d.pop("included_quantity"))

        connection_cost_estimate_lines_item = cls(
            key=key,
            sku=sku,
            meter_contract_id=meter_contract_id,
            priced=priced,
            quantity_to_date=quantity_to_date,
            quantity_projected=quantity_projected,
            amount_to_date=amount_to_date,
            amount_projected=amount_projected,
            funding_method=funding_method,
            unit_rate=unit_rate,
            rate_per_quantity=rate_per_quantity,
            included_quantity=included_quantity,
        )

        connection_cost_estimate_lines_item.additional_properties = d
        return connection_cost_estimate_lines_item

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
