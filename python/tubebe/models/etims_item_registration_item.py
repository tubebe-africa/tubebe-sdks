# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.etims_item_registration_item_outcome import (
    EtimsItemRegistrationItemOutcome,
    check_etims_item_registration_item_outcome,
)

T = TypeVar("T", bound="EtimsItemRegistrationItem")


@_attrs_define
class EtimsItemRegistrationItem:
    product_id: str
    outcome: EtimsItemRegistrationItemOutcome
    """ registered: KRA answered 000 and the code is on the product; existing: it already had a code (never
    changed); refused: KRA refused it (its code; nothing recorded); unknown: KRA's answer was lost (register it
    again: the same code is sent); not_sent: the run stopped before it. """
    item_code: None | str
    """ The product's item code when registered or existing. """
    item_class: None | str
    package_unit: None | str
    quantity_unit: None | str
    item_registration_id: None | str
    """ The recorded registration, when registered. """
    kra_result_code: None | str
    """ KRA's result code verbatim. """
    kra_result_message: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        product_id = self.product_id

        outcome: str = self.outcome

        item_code: None | str
        item_code = self.item_code

        item_class: None | str
        item_class = self.item_class

        package_unit: None | str
        package_unit = self.package_unit

        quantity_unit: None | str
        quantity_unit = self.quantity_unit

        item_registration_id: None | str
        item_registration_id = self.item_registration_id

        kra_result_code: None | str
        kra_result_code = self.kra_result_code

        kra_result_message: None | str
        kra_result_message = self.kra_result_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "product_id": product_id,
                "outcome": outcome,
                "item_code": item_code,
                "item_class": item_class,
                "package_unit": package_unit,
                "quantity_unit": quantity_unit,
                "item_registration_id": item_registration_id,
                "kra_result_code": kra_result_code,
                "kra_result_message": kra_result_message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        product_id = d.pop("product_id")

        outcome = check_etims_item_registration_item_outcome(d.pop("outcome"))

        def _parse_item_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        item_code = _parse_item_code(d.pop("item_code"))

        def _parse_item_class(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        item_class = _parse_item_class(d.pop("item_class"))

        def _parse_package_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_unit = _parse_package_unit(d.pop("package_unit"))

        def _parse_quantity_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        quantity_unit = _parse_quantity_unit(d.pop("quantity_unit"))

        def _parse_item_registration_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        item_registration_id = _parse_item_registration_id(
            d.pop("item_registration_id")
        )

        def _parse_kra_result_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        kra_result_code = _parse_kra_result_code(d.pop("kra_result_code"))

        def _parse_kra_result_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        kra_result_message = _parse_kra_result_message(d.pop("kra_result_message"))

        etims_item_registration_item = cls(
            product_id=product_id,
            outcome=outcome,
            item_code=item_code,
            item_class=item_class,
            package_unit=package_unit,
            quantity_unit=quantity_unit,
            item_registration_id=item_registration_id,
            kra_result_code=kra_result_code,
            kra_result_message=kra_result_message,
        )

        etims_item_registration_item.additional_properties = d
        return etims_item_registration_item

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
