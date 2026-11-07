# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.incoterm_rule import IncotermRule, check_incoterm_rule
from ..types import UNSET, Unset

T = TypeVar("T", bound="Incoterm")


@_attrs_define
class Incoterm:
    """An Incoterms® 2020 rule with its named place (roadmap 20.25; international_trade_terms_enabled; off, a request that
    carries one is refused with 422 unknown_field). Information on the trade: Tubebe never changes a custodian, an
    owner, a price or a payment because of it. On a consignment the trace shows where risk passes under it
    (risk_transfer).

    """

    rule: IncotermRule
    """ The Incoterms 2020 rule. FAS, FOB, CFR and CIF are for sea and inland waterway transport only: a consignment
    by air or road refuses them (422 incoterm_not_for_mode). """
    place: str
    """ The named place, as a UN/LOCODE (e.g. KENBO, Jomo Kenyatta airport; NLRTM, Rotterdam). """
    place_detail: str | Unset = UNSET
    """ Optional words for the place within the town or port (e.g. "Pack house, gate 2"). """

    def to_dict(self) -> dict[str, Any]:
        rule: str = self.rule

        place = self.place

        place_detail = self.place_detail

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "rule": rule,
                "place": place,
            }
        )
        if place_detail is not UNSET:
            field_dict["place_detail"] = place_detail

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rule = check_incoterm_rule(d.pop("rule"))

        place = d.pop("place")

        place_detail = d.pop("place_detail", UNSET)

        incoterm = cls(
            rule=rule,
            place=place,
            place_detail=place_detail,
        )

        return incoterm
