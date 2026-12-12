# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.etims_item_blocker import EtimsItemBlocker, check_etims_item_blocker
from ..models.etims_item_object import EtimsItemObject, check_etims_item_object

if TYPE_CHECKING:
    from ..models.etims_item_registration_record import EtimsItemRegistrationRecord


T = TypeVar("T", bound="EtimsItem")


@_attrs_define
class EtimsItem:
    """One of your products as an eTIMS item. Registered means it carries its eTIMS item code."""

    product_id: str
    object_: EtimsItemObject
    name: str
    item_type: str
    """ goods, raw_material or service (KRA item type 2, 1, 3). """
    registered: bool
    item_code: None | str
    """ The eTIMS item code (KRA's itemCd); null until registered. """
    item_class: None | str
    """ KRA's item class (itemClsCd); null when the product has none. """
    package_unit: None | str
    """ Packaging unit (pkgUnitCd); NT is used when none is set. """
    quantity_unit: str
    """ The product's base unit, reported as KRA's quantity unit (qtyUnitCd). """
    tax_code: None | str
    """ The eTIMS tax class (A to E). """
    origin_country: None | str
    """ Country of origin; KE is used when none is set. """
    blockers: list[EtimsItemBlocker]
    """ Empty when registered, or when it can be registered. """
    registration: EtimsItemRegistrationRecord | None
    """ Null when none is recorded (also for a code set outside Tubebe's registration). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.etims_item_registration_record import (
            EtimsItemRegistrationRecord,
        )

        product_id = self.product_id

        object_: str = self.object_

        name = self.name

        item_type = self.item_type

        registered = self.registered

        item_code: None | str
        item_code = self.item_code

        item_class: None | str
        item_class = self.item_class

        package_unit: None | str
        package_unit = self.package_unit

        quantity_unit = self.quantity_unit

        tax_code: None | str
        tax_code = self.tax_code

        origin_country: None | str
        origin_country = self.origin_country

        blockers = []
        for blockers_item_data in self.blockers:
            blockers_item: str = blockers_item_data
            blockers.append(blockers_item)

        registration: dict[str, Any] | None
        if isinstance(self.registration, EtimsItemRegistrationRecord):
            registration = self.registration.to_dict()
        else:
            registration = self.registration

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "product_id": product_id,
                "object": object_,
                "name": name,
                "item_type": item_type,
                "registered": registered,
                "item_code": item_code,
                "item_class": item_class,
                "package_unit": package_unit,
                "quantity_unit": quantity_unit,
                "tax_code": tax_code,
                "origin_country": origin_country,
                "blockers": blockers,
                "registration": registration,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.etims_item_registration_record import (
            EtimsItemRegistrationRecord,
        )

        d = dict(src_dict)
        product_id = d.pop("product_id")

        object_ = check_etims_item_object(d.pop("object"))

        name = d.pop("name")

        item_type = d.pop("item_type")

        registered = d.pop("registered")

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

        quantity_unit = d.pop("quantity_unit")

        def _parse_tax_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tax_code = _parse_tax_code(d.pop("tax_code"))

        def _parse_origin_country(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        origin_country = _parse_origin_country(d.pop("origin_country"))

        blockers = []
        _blockers = d.pop("blockers")
        for blockers_item_data in _blockers:
            blockers_item = check_etims_item_blocker(blockers_item_data)

            blockers.append(blockers_item)

        def _parse_registration(data: object) -> EtimsItemRegistrationRecord | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                registration_type_0 = EtimsItemRegistrationRecord.from_dict(data)

                return registration_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EtimsItemRegistrationRecord | None, data)

        registration = _parse_registration(d.pop("registration"))

        etims_item = cls(
            product_id=product_id,
            object_=object_,
            name=name,
            item_type=item_type,
            registered=registered,
            item_code=item_code,
            item_class=item_class,
            package_unit=package_unit,
            quantity_unit=quantity_unit,
            tax_code=tax_code,
            origin_country=origin_country,
            blockers=blockers,
            registration=registration,
        )

        etims_item.additional_properties = d
        return etims_item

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
