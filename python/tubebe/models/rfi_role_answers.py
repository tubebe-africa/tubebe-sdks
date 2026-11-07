# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rfi_role_answers_amounts import RfiRoleAnswersAmounts
    from ..models.rfi_role_answers_features import RfiRoleAnswersFeatures
    from ..models.rfi_role_answers_numbers import RfiRoleAnswersNumbers


T = TypeVar("T", bound="RfiRoleAnswers")


@_attrs_define
class RfiRoleAnswers:
    subtype: str | Unset = UNSET
    """ An option value of the role's subtype (needed to submit). """
    numbers: RfiRoleAnswersNumbers | Unset = UNSET
    """ Counts by the spec's field names. """
    amounts: RfiRoleAnswersAmounts | Unset = UNSET
    """ Money by the spec's field names (financing_value for bank_lender, premium_value for insurer). """
    features: RfiRoleAnswersFeatures | Unset = UNSET
    """ yes, maybe or no (unanswered: no). """

    def to_dict(self) -> dict[str, Any]:
        subtype = self.subtype

        numbers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.numbers, Unset):
            numbers = self.numbers.to_dict()

        amounts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amounts, Unset):
            amounts = self.amounts.to_dict()

        features: dict[str, Any] | Unset = UNSET
        if not isinstance(self.features, Unset):
            features = self.features.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if subtype is not UNSET:
            field_dict["subtype"] = subtype
        if numbers is not UNSET:
            field_dict["numbers"] = numbers
        if amounts is not UNSET:
            field_dict["amounts"] = amounts
        if features is not UNSET:
            field_dict["features"] = features

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rfi_role_answers_amounts import (
            RfiRoleAnswersAmounts,
        )
        from ..models.rfi_role_answers_features import (
            RfiRoleAnswersFeatures,
        )
        from ..models.rfi_role_answers_numbers import (
            RfiRoleAnswersNumbers,
        )

        d = dict(src_dict)
        subtype = d.pop("subtype", UNSET)

        _numbers = d.pop("numbers", UNSET)
        numbers: RfiRoleAnswersNumbers | Unset
        if isinstance(_numbers, Unset):
            numbers = UNSET
        else:
            numbers = RfiRoleAnswersNumbers.from_dict(_numbers)

        _amounts = d.pop("amounts", UNSET)
        amounts: RfiRoleAnswersAmounts | Unset
        if isinstance(_amounts, Unset):
            amounts = UNSET
        else:
            amounts = RfiRoleAnswersAmounts.from_dict(_amounts)

        _features = d.pop("features", UNSET)
        features: RfiRoleAnswersFeatures | Unset
        if isinstance(_features, Unset):
            features = UNSET
        else:
            features = RfiRoleAnswersFeatures.from_dict(_features)

        rfi_role_answers = cls(
            subtype=subtype,
            numbers=numbers,
            amounts=amounts,
            features=features,
        )

        return rfi_role_answers
