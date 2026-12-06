# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.product_item_type import ProductItemType, check_product_item_type
from ..models.product_regulated_category import (
    ProductRegulatedCategory,
    check_product_regulated_category,
)
from ..models.product_status import ProductStatus, check_product_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.classification import Classification
    from ..models.custom_fields import CustomFields
    from ..models.health_product import HealthProduct
    from ..models.metadata import Metadata
    from ..models.object_origin import ObjectOrigin
    from ..models.product_gs1 import ProductGS1
    from ..models.quantity import Quantity
    from ..models.source_values import SourceValues


T = TypeVar("T", bound="Product")


@_attrs_define
class Product:
    id: str
    object_: Literal["product"]
    organization_id: str
    """ The brand owner or supplier that manages this product record. """
    name: str
    status: ProductStatus
    created_at: datetime.datetime
    gtin: str | Unset = UNSET
    """ GS1 GTIN-8, 12, 13 or 14. """
    sku: str | Unset = UNSET
    """ The organisation's own code. """
    description: str | Unset = UNSET
    brand: str | Unset = UNSET
    base_unit: str | Unset = UNSET
    """ UN/ECE Rec 20 unit (EA, KGM…). """
    pack_size: Quantity | Unset = UNSET
    tax_code: str | Unset = UNSET
    """ Tax class used for eTIMS invoicing (for example B = 16% VAT). """
    classification: Classification | Unset = UNSET
    """ Commodity classification of the product (UBL BT-158; eTIMS itemClsCd). """
    item_type: ProductItemType | Unset = UNSET
    """ eTIMS item type (itemTyCd). Default goods. """
    origin_country: str | Unset = UNSET
    """ ISO 3166-1 alpha-2 country of origin (UBL BT-159; eTIMS orgnNatCd). """
    package_unit: str | Unset = UNSET
    """ UN/ECE Recommendation 21 package code (eTIMS pkgUnitCd), e.g. CT carton, BG bag. """
    etims_item_code: str | Unset = UNSET
    """ Item code assigned when the product is registered with eTIMS (itemCd). """
    gs1: ProductGS1 | Unset = UNSET
    """ The GTIN's GS1 status for the product's organisation (read-only; absent without a GTIN). verified: the GTIN
    is
    under a GS1 company prefix that Tubebe checked against the GS1 member organisation's evidence (GS1 Kenya's
    membership certificate or licence letter) for this organisation. outside_verified_prefix: the organisation has
    verified prefixes but this GTIN is under none of them (a typing error, or another company's GTIN). unverified:
    nothing verified yet; the GTIN is self-declared and only its check digit is proven. A GTIN-8 is never verified
    here (GS1-8 prefixes are licensed per item). To have a prefix verified, send the certificate to
    support@tubebe.africa.
     """
    health_product: HealthProduct | Unset = UNSET
    """ PPB product master data of a health product and technology (HPT; PPB CEO/EIU/STD/001 Annex I). A product
    with it is an HPT: its stock movements (except counts) and despatch lines carry a batch (GS1 AI 10: 1 to 20
    characters of set 82) and an expiry date, a shipment carrying an open HPT order line declares its lines, and it
    always has a GTIN. """
    regulated_category: ProductRegulatedCategory | Unset = UNSET
    """ Alcohol or tobacco: the supplier's statement of a regulated category. Medicines are health_product. Online
    consumer sale of a regulated product is refused (POST /inventory/reservations, channel storefront: 422
    category_not_permitted on product_id); trade between businesses and the pos channel continue. Not with
    health_product. """
    custom_fields: CustomFields | Unset = UNSET
    """ Namespaced custom fields (`<namespace>.<field>`), typed and validated against the organisation's
    definitions. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    origin: ObjectOrigin | Unset = UNSET
    """ Which of your connections created this object: set when the write sent the `Tubebe-Connection` header. Shown
    to the connection's own organisation only (never to a counterparty); absent otherwise. """
    source_values: SourceValues | Unset = UNSET
    """ What the source system itself said about this object, kept verbatim beside Tubebe's canonical fields (which
    stay authoritative): its own status and its description, its codes, and the local time it gave. Recorded with
    the connection that relayed it and when Tubebe received it. Shown to the connection's own organisation only
    (never to a counterparty); absent otherwise. Shown while connector_kit_enabled is on for your organisation. """
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        organization_id = self.organization_id

        name = self.name

        status: str = self.status

        created_at = self.created_at.isoformat()

        gtin = self.gtin

        sku = self.sku

        description = self.description

        brand = self.brand

        base_unit = self.base_unit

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

        etims_item_code = self.etims_item_code

        gs1: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gs1, Unset):
            gs1 = self.gs1.to_dict()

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

        origin: dict[str, Any] | Unset = UNSET
        if not isinstance(self.origin, Unset):
            origin = self.origin.to_dict()

        source_values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_values, Unset):
            source_values = self.source_values.to_dict()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "organization_id": organization_id,
                "name": name,
                "status": status,
                "created_at": created_at,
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
        if base_unit is not UNSET:
            field_dict["base_unit"] = base_unit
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
        if etims_item_code is not UNSET:
            field_dict["etims_item_code"] = etims_item_code
        if gs1 is not UNSET:
            field_dict["gs1"] = gs1
        if health_product is not UNSET:
            field_dict["health_product"] = health_product
        if regulated_category is not UNSET:
            field_dict["regulated_category"] = regulated_category
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if origin is not UNSET:
            field_dict["origin"] = origin
        if source_values is not UNSET:
            field_dict["source_values"] = source_values
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.classification import Classification
        from ..models.custom_fields import CustomFields
        from ..models.health_product import HealthProduct
        from ..models.metadata import Metadata
        from ..models.object_origin import ObjectOrigin
        from ..models.product_gs1 import ProductGS1
        from ..models.quantity import Quantity
        from ..models.source_values import SourceValues

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["product"], d.pop("object"))
        if object_ != "product":
            raise ValueError(f"object must match const 'product', got '{object_}'")

        organization_id = d.pop("organization_id")

        name = d.pop("name")

        status = check_product_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        gtin = d.pop("gtin", UNSET)

        sku = d.pop("sku", UNSET)

        description = d.pop("description", UNSET)

        brand = d.pop("brand", UNSET)

        base_unit = d.pop("base_unit", UNSET)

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
        item_type: ProductItemType | Unset
        if isinstance(_item_type, Unset):
            item_type = UNSET
        else:
            item_type = check_product_item_type(_item_type)

        origin_country = d.pop("origin_country", UNSET)

        package_unit = d.pop("package_unit", UNSET)

        etims_item_code = d.pop("etims_item_code", UNSET)

        _gs1 = d.pop("gs1", UNSET)
        gs1: ProductGS1 | Unset
        if isinstance(_gs1, Unset):
            gs1 = UNSET
        else:
            gs1 = ProductGS1.from_dict(_gs1)

        _health_product = d.pop("health_product", UNSET)
        health_product: HealthProduct | Unset
        if isinstance(_health_product, Unset):
            health_product = UNSET
        else:
            health_product = HealthProduct.from_dict(_health_product)

        _regulated_category = d.pop("regulated_category", UNSET)
        regulated_category: ProductRegulatedCategory | Unset
        if isinstance(_regulated_category, Unset):
            regulated_category = UNSET
        else:
            regulated_category = check_product_regulated_category(_regulated_category)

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

        _origin = d.pop("origin", UNSET)
        origin: ObjectOrigin | Unset
        if isinstance(_origin, Unset):
            origin = UNSET
        else:
            origin = ObjectOrigin.from_dict(_origin)

        _source_values = d.pop("source_values", UNSET)
        source_values: SourceValues | Unset
        if isinstance(_source_values, Unset):
            source_values = UNSET
        else:
            source_values = SourceValues.from_dict(_source_values)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        product = cls(
            id=id,
            object_=object_,
            organization_id=organization_id,
            name=name,
            status=status,
            created_at=created_at,
            gtin=gtin,
            sku=sku,
            description=description,
            brand=brand,
            base_unit=base_unit,
            pack_size=pack_size,
            tax_code=tax_code,
            classification=classification,
            item_type=item_type,
            origin_country=origin_country,
            package_unit=package_unit,
            etims_item_code=etims_item_code,
            gs1=gs1,
            health_product=health_product,
            regulated_category=regulated_category,
            custom_fields=custom_fields,
            metadata=metadata,
            origin=origin,
            source_values=source_values,
            updated_at=updated_at,
        )

        product.additional_properties = d
        return product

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
