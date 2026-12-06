# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.product_create_item_type import (
    ProductCreateItemType,
    check_product_create_item_type,
)
from ..models.product_create_regulated_category import (
    ProductCreateRegulatedCategory,
    check_product_create_regulated_category,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.classification import Classification
    from ..models.custom_fields import CustomFields
    from ..models.health_product_input import HealthProductInput
    from ..models.metadata import Metadata
    from ..models.quantity import Quantity
    from ..models.source_values_input import SourceValuesInput


T = TypeVar("T", bound="ProductCreate")


@_attrs_define
class ProductCreate:
    name: str
    base_unit: str
    gtin: str | Unset = UNSET
    sku: str | Unset = UNSET
    description: str | Unset = UNSET
    brand: str | Unset = UNSET
    pack_size: Quantity | Unset = UNSET
    tax_code: str | Unset = UNSET
    classification: Classification | Unset = UNSET
    """ Commodity classification of the product (UBL BT-158; eTIMS itemClsCd). """
    item_type: ProductCreateItemType | Unset = UNSET
    """ eTIMS item type (itemTyCd). Default goods. """
    origin_country: str | Unset = UNSET
    """ ISO 3166-1 alpha-2 country of origin (UBL BT-159; eTIMS orgnNatCd). """
    package_unit: str | Unset = UNSET
    """ UN/ECE Recommendation 21 package code (eTIMS pkgUnitCd), e.g. CT carton, BG bag. """
    health_product: HealthProductInput | Unset = UNSET
    regulated_category: ProductCreateRegulatedCategory | Unset = UNSET
    """ Alcohol or tobacco: the supplier's statement of a regulated category. Medicines are health_product. Online
    consumer sale of a regulated product is refused (POST /inventory/reservations, channel storefront: 422
    category_not_permitted on product_id); trade between businesses and the pos channel continue. Not with
    health_product. """
    custom_fields: CustomFields | Unset = UNSET
    """ Namespaced custom fields (`<namespace>.<field>`), typed and validated against the organisation's
    definitions. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    source_values: SourceValuesInput | Unset = UNSET
    """ What the source system said, sent by a connector beside the canonical fields. Needs the Tubebe-Connection
    header naming the connection that relays it (422 needs_tubebe_connection); while connector_kit_enabled is off
    for your organisation it is refused as unknown_field. At least one value (at_least_one_value). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        base_unit = self.base_unit

        gtin = self.gtin

        sku = self.sku

        description = self.description

        brand = self.brand

        pack_size: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pack_size, Unset):
            pack_size = self.pack_size.to_dict()

        tax_code = self.tax_code

        classification: dict[str, Any] | Unset = UNSET
        if not isinstance(self.classification, Unset):
            classification = self.classification.to_dict()

        item_type: str | Unset = UNSET
        if not isinstance(self.item_type, Unset):
            item_type = self.item_type

        origin_country = self.origin_country

        package_unit = self.package_unit

        health_product: dict[str, Any] | Unset = UNSET
        if not isinstance(self.health_product, Unset):
            health_product = self.health_product.to_dict()

        regulated_category: str | Unset = UNSET
        if not isinstance(self.regulated_category, Unset):
            regulated_category = self.regulated_category

        custom_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = self.custom_fields.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        source_values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_values, Unset):
            source_values = self.source_values.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "base_unit": base_unit,
            }
        )
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if sku is not UNSET:
            field_dict["sku"] = sku
        if description is not UNSET:
            field_dict["description"] = description
        if brand is not UNSET:
            field_dict["brand"] = brand
        if pack_size is not UNSET:
            field_dict["pack_size"] = pack_size
        if tax_code is not UNSET:
            field_dict["tax_code"] = tax_code
        if classification is not UNSET:
            field_dict["classification"] = classification
        if item_type is not UNSET:
            field_dict["item_type"] = item_type
        if origin_country is not UNSET:
            field_dict["origin_country"] = origin_country
        if package_unit is not UNSET:
            field_dict["package_unit"] = package_unit
        if health_product is not UNSET:
            field_dict["health_product"] = health_product
        if regulated_category is not UNSET:
            field_dict["regulated_category"] = regulated_category
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if source_values is not UNSET:
            field_dict["source_values"] = source_values

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.classification import Classification
        from ..models.custom_fields import CustomFields
        from ..models.health_product_input import HealthProductInput
        from ..models.metadata import Metadata
        from ..models.quantity import Quantity
        from ..models.source_values_input import SourceValuesInput

        d = dict(src_dict)
        name = d.pop("name")

        base_unit = d.pop("base_unit")

        gtin = d.pop("gtin", UNSET)

        sku = d.pop("sku", UNSET)

        description = d.pop("description", UNSET)

        brand = d.pop("brand", UNSET)

        _pack_size = d.pop("pack_size", UNSET)
        pack_size: Quantity | Unset
        if isinstance(_pack_size, Unset):
            pack_size = UNSET
        else:
            pack_size = Quantity.from_dict(_pack_size)

        tax_code = d.pop("tax_code", UNSET)

        _classification = d.pop("classification", UNSET)
        classification: Classification | Unset
        if isinstance(_classification, Unset):
            classification = UNSET
        else:
            classification = Classification.from_dict(_classification)

        _item_type = d.pop("item_type", UNSET)
        item_type: ProductCreateItemType | Unset
        if isinstance(_item_type, Unset):
            item_type = UNSET
        else:
            item_type = check_product_create_item_type(_item_type)

        origin_country = d.pop("origin_country", UNSET)

        package_unit = d.pop("package_unit", UNSET)

        _health_product = d.pop("health_product", UNSET)
        health_product: HealthProductInput | Unset
        if isinstance(_health_product, Unset):
            health_product = UNSET
        else:
            health_product = HealthProductInput.from_dict(_health_product)

        _regulated_category = d.pop("regulated_category", UNSET)
        regulated_category: ProductCreateRegulatedCategory | Unset
        if isinstance(_regulated_category, Unset):
            regulated_category = UNSET
        else:
            regulated_category = check_product_create_regulated_category(
                _regulated_category
            )

        _custom_fields = d.pop("custom_fields", UNSET)
        custom_fields: CustomFields | Unset
        if isinstance(_custom_fields, Unset):
            custom_fields = UNSET
        else:
            custom_fields = CustomFields.from_dict(_custom_fields)

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

        _source_values = d.pop("source_values", UNSET)
        source_values: SourceValuesInput | Unset
        if isinstance(_source_values, Unset):
            source_values = UNSET
        else:
            source_values = SourceValuesInput.from_dict(_source_values)

        product_create = cls(
            name=name,
            base_unit=base_unit,
            gtin=gtin,
            sku=sku,
            description=description,
            brand=brand,
            pack_size=pack_size,
            tax_code=tax_code,
            classification=classification,
            item_type=item_type,
            origin_country=origin_country,
            package_unit=package_unit,
            health_product=health_product,
            regulated_category=regulated_category,
            custom_fields=custom_fields,
            metadata=metadata,
            source_values=source_values,
        )

        product_create.additional_properties = d
        return product_create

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
