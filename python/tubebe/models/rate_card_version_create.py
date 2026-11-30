# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rate_card_rules import RateCardRules


T = TypeVar("T", bound="RateCardVersionCreate")


@_attrs_define
class RateCardVersionCreate:
    based_on_version: int
    """ The card's current version you based the change on; another one answers 409 rate_card_changed. """
    rules: RateCardRules
    """ The rules of one rate card version, all set by the carrier. Every amount is in KES with at most two decimals
    and never negative. A component that is null (or an empty band list) is not charged. Prices are VAT exclusive:
    VAT at the standard rate is added only when the carrier is VAT-registered. """
    notes: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        based_on_version = self.based_on_version

        rules = self.rules.to_dict()

        notes = self.notes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "based_on_version": based_on_version,
                "rules": rules,
            }
        )
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rate_card_rules import RateCardRules

        d = dict(src_dict)
        based_on_version = d.pop("based_on_version")

        rules = RateCardRules.from_dict(d.pop("rules"))

        notes = d.pop("notes", UNSET)

        rate_card_version_create = cls(
            based_on_version=based_on_version,
            rules=rules,
            notes=notes,
        )

        return rate_card_version_create
