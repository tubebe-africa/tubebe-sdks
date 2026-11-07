# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.partner_proposed_offer_delivery_model import (
    PartnerProposedOfferDeliveryModel,
    check_partner_proposed_offer_delivery_model,
)
from ..models.partner_proposed_offer_type import (
    PartnerProposedOfferType,
    check_partner_proposed_offer_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerProposedOffer")


@_attrs_define
class PartnerProposedOffer:
    """Only when listing_interest is yes (otherwise 422). Interest only; nothing is listed."""

    type_: PartnerProposedOfferType | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    """ Plain text. """
    regions: list[str] | Unset = UNSET
    delivery_model: PartnerProposedOfferDeliveryModel | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        name = self.name

        description = self.description

        regions: list[str] | Unset = UNSET
        if not isinstance(self.regions, Unset):
            regions = self.regions

        delivery_model: str | Unset = UNSET
        if not isinstance(self.delivery_model, Unset):
            delivery_model = self.delivery_model

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if regions is not UNSET:
            field_dict["regions"] = regions
        if delivery_model is not UNSET:
            field_dict["delivery_model"] = delivery_model

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: PartnerProposedOfferType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_partner_proposed_offer_type(_type_)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        regions = cast(list[str], d.pop("regions", UNSET))

        _delivery_model = d.pop("delivery_model", UNSET)
        delivery_model: PartnerProposedOfferDeliveryModel | Unset
        if isinstance(_delivery_model, Unset):
            delivery_model = UNSET
        else:
            delivery_model = check_partner_proposed_offer_delivery_model(
                _delivery_model
            )

        partner_proposed_offer = cls(
            type_=type_,
            name=name,
            description=description,
            regions=regions,
            delivery_model=delivery_model,
        )

        return partner_proposed_offer
