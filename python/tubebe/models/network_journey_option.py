# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.network_journey import NetworkJourney, check_network_journey
from ..models.network_product import NetworkProduct, check_network_product

T = TypeVar("T", bound="NetworkJourneyOption")


@_attrs_define
class NetworkJourneyOption:
    journey: NetworkJourney
    """ The governed adoption journeys (Network Framework): J1 Join the network, J2 Control my stock, J3 Run my
    warehouse, J4 Manage orders and distribution, J5 Be found and sell online, J6 Deliver and prove it, J7 Add
    operations to my accounting, J8 Add a WMS to my ERP, J9 Connect what I already run, J10 Build on Tubebe, J11
    Serve the network as a regulated partner. """
    journey_name: str
    product: NetworkProduct
    product_name: str

    def to_dict(self) -> dict[str, Any]:
        journey: str = self.journey

        journey_name = self.journey_name

        product: str = self.product

        product_name = self.product_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "journey": journey,
                "journey_name": journey_name,
                "product": product,
                "product_name": product_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        journey = check_network_journey(d.pop("journey"))

        journey_name = d.pop("journey_name")

        product = check_network_product(d.pop("product"))

        product_name = d.pop("product_name")

        network_journey_option = cls(
            journey=journey,
            journey_name=journey_name,
            product=product,
            product_name=product_name,
        )

        return network_journey_option
