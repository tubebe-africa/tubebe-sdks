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

from ..models.offer_status import OfferStatus, check_offer_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metadata import Metadata
    from ..models.money import Money
    from ..models.quantity import Quantity


T = TypeVar("T", bound="Offer")


@_attrs_define
class Offer:
    """A supplier's price for a product to a buyer or a buyer group (price list, volume or contract pricing)."""

    id: str
    object_: Literal["offer"]
    supplier_id: str
    product_id: str
    unit_price: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    status: OfferStatus
    created_at: datetime.datetime
    buyer_id: str | Unset = UNSET
    """ The one buyer this price is for. Omit it for a price list, which every signed-in member organisation can
    read, competitors included; set it for a negotiated or contract price. """
    min_quantity: Quantity | Unset = UNSET
    valid_from: datetime.date | Unset = UNSET
    valid_to: datetime.date | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        supplier_id = self.supplier_id

        product_id = self.product_id

        unit_price = self.unit_price.to_dict()

        status: str = self.status

        created_at = self.created_at.isoformat()

        buyer_id = self.buyer_id

        min_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.min_quantity, Unset):
            min_quantity = self.min_quantity.to_dict()

        valid_from: str | Unset = UNSET
        if not isinstance(self.valid_from, Unset):
            valid_from = self.valid_from.isoformat()

        valid_to: str | Unset = UNSET
        if not isinstance(self.valid_to, Unset):
            valid_to = self.valid_to.isoformat()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "supplier_id": supplier_id,
                "product_id": product_id,
                "unit_price": unit_price,
                "status": status,
                "created_at": created_at,
            }
        )
        if buyer_id is not UNSET:
            field_dict["buyer_id"] = buyer_id
        if min_quantity is not UNSET:
            field_dict["min_quantity"] = min_quantity
        if valid_from is not UNSET:
            field_dict["valid_from"] = valid_from
        if valid_to is not UNSET:
            field_dict["valid_to"] = valid_to
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.metadata import Metadata
        from ..models.money import Money
        from ..models.quantity import Quantity

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["offer"], d.pop("object"))
        if object_ != "offer":
            raise ValueError(f"object must match const 'offer', got '{object_}'")

        supplier_id = d.pop("supplier_id")

        product_id = d.pop("product_id")

        unit_price = Money.from_dict(d.pop("unit_price"))

        status = check_offer_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        buyer_id = d.pop("buyer_id", UNSET)

        _min_quantity = d.pop("min_quantity", UNSET)
        min_quantity: Quantity | Unset
        if isinstance(_min_quantity, Unset):
            min_quantity = UNSET
        else:
            min_quantity = Quantity.from_dict(_min_quantity)

        _valid_from = d.pop("valid_from", UNSET)
        valid_from: datetime.date | Unset
        if isinstance(_valid_from, Unset):
            valid_from = UNSET
        else:
            valid_from = datetime.date.fromisoformat(_valid_from)

        _valid_to = d.pop("valid_to", UNSET)
        valid_to: datetime.date | Unset
        if isinstance(_valid_to, Unset):
            valid_to = UNSET
        else:
            valid_to = datetime.date.fromisoformat(_valid_to)

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

        offer = cls(
            id=id,
            object_=object_,
            supplier_id=supplier_id,
            product_id=product_id,
            unit_price=unit_price,
            status=status,
            created_at=created_at,
            buyer_id=buyer_id,
            min_quantity=min_quantity,
            valid_from=valid_from,
            valid_to=valid_to,
            metadata=metadata,
        )

        offer.additional_properties = d
        return offer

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
