# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.network_journey import NetworkJourney, check_network_journey
from ..models.network_product import NetworkProduct, check_network_product

if TYPE_CHECKING:
    from ..models.network_journey_option import NetworkJourneyOption
    from ..models.network_reason import NetworkReason


T = TypeVar("T", bound="NetworkRecommendation")


@_attrs_define
class NetworkRecommendation:
    """The router's recommendation (deterministic, versioned): one journey and product, why, the first step and up to two
    alternatives. Advice only: binding is always false, and it carries no price. The intake recomputes it from the same
    answers and stores it with the request.

    """

    object_: Literal["network_recommendation"]
    version: str
    """ The rule table: join-router-1, or join-router-2 while join_cross_border_enabled is on (join-router-1 with
    rule R3b for overseas buyers of Kenyan exporters). """
    rule: str
    """ The rule that matched (R1_regulated ... R6_systems; R3b_overseas_buyer under join-router-2). """
    journey: NetworkJourney
    """ The governed adoption journeys (Network Framework): J1 Join the network, J2 Control my stock, J3 Run my
    warehouse, J4 Manage orders and distribution, J5 Be found and sell online, J6 Deliver and prove it, J7 Add
    operations to my accounting, J8 Add a WMS to my ERP, J9 Connect what I already run, J10 Build on Tubebe, J11
    Serve the network as a regulated partner. """
    journey_name: str
    product: NetworkProduct
    product_name: str
    why: list[NetworkReason]
    first_step: NetworkReason
    alternatives: list[NetworkJourneyOption]
    binding: bool

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        version = self.version

        rule = self.rule

        journey: str = self.journey

        journey_name = self.journey_name

        product: str = self.product

        product_name = self.product_name

        why = []
        for why_item_data in self.why:
            why_item = why_item_data.to_dict()
            why.append(why_item)

        first_step = self.first_step.to_dict()

        alternatives = []
        for alternatives_item_data in self.alternatives:
            alternatives_item = alternatives_item_data.to_dict()
            alternatives.append(alternatives_item)

        binding = self.binding

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "version": version,
                "rule": rule,
                "journey": journey,
                "journey_name": journey_name,
                "product": product,
                "product_name": product_name,
                "why": why,
                "first_step": first_step,
                "alternatives": alternatives,
                "binding": binding,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.network_journey_option import (
            NetworkJourneyOption,
        )
        from ..models.network_reason import NetworkReason

        d = dict(src_dict)
        object_ = cast(Literal["network_recommendation"], d.pop("object"))
        if object_ != "network_recommendation":
            raise ValueError(
                f"object must match const 'network_recommendation', got '{object_}'"
            )

        version = d.pop("version")

        rule = d.pop("rule")

        journey = check_network_journey(d.pop("journey"))

        journey_name = d.pop("journey_name")

        product = check_network_product(d.pop("product"))

        product_name = d.pop("product_name")

        why = []
        _why = d.pop("why")
        for why_item_data in _why:
            why_item = NetworkReason.from_dict(why_item_data)

            why.append(why_item)

        first_step = NetworkReason.from_dict(d.pop("first_step"))

        alternatives = []
        _alternatives = d.pop("alternatives")
        for alternatives_item_data in _alternatives:
            alternatives_item = NetworkJourneyOption.from_dict(alternatives_item_data)

            alternatives.append(alternatives_item)

        binding = d.pop("binding")

        network_recommendation = cls(
            object_=object_,
            version=version,
            rule=rule,
            journey=journey,
            journey_name=journey_name,
            product=product,
            product_name=product_name,
            why=why,
            first_step=first_step,
            alternatives=alternatives,
            binding=binding,
        )

        return network_recommendation
