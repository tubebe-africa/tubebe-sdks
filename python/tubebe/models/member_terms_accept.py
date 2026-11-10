# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.member_terms_accept_surface import (
    MemberTermsAcceptSurface,
    check_member_terms_accept_surface,
)
from ..models.terms_acceptance_method import (
    TermsAcceptanceMethod,
    check_terms_acceptance_method,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.terms_acceptance_input import TermsAcceptanceInput


T = TypeVar("T", bound="MemberTermsAccept")


@_attrs_define
class MemberTermsAccept:
    surface: MemberTermsAcceptSurface
    acceptances: list[TermsAcceptanceInput]
    """ Every pending document at its current version. """
    acceptance_method: TermsAcceptanceMethod | Unset = UNSET
    """ How the documents were accepted. checkbox+button for the apps' unticked box and button; api otherwise. """

    def to_dict(self) -> dict[str, Any]:
        surface: str = self.surface

        acceptances = []
        for acceptances_item_data in self.acceptances:
            acceptances_item = acceptances_item_data.to_dict()
            acceptances.append(acceptances_item)

        acceptance_method: str | Unset = UNSET
        if not isinstance(self.acceptance_method, Unset):
            acceptance_method = self.acceptance_method

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "surface": surface,
                "acceptances": acceptances,
            }
        )
        if acceptance_method is not UNSET:
            field_dict["acceptance_method"] = acceptance_method

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.terms_acceptance_input import (
            TermsAcceptanceInput,
        )

        d = dict(src_dict)
        surface = check_member_terms_accept_surface(d.pop("surface"))

        acceptances = []
        _acceptances = d.pop("acceptances")
        for acceptances_item_data in _acceptances:
            acceptances_item = TermsAcceptanceInput.from_dict(acceptances_item_data)

            acceptances.append(acceptances_item)

        _acceptance_method = d.pop("acceptance_method", UNSET)
        acceptance_method: TermsAcceptanceMethod | Unset
        if isinstance(_acceptance_method, Unset):
            acceptance_method = UNSET
        else:
            acceptance_method = check_terms_acceptance_method(_acceptance_method)

        member_terms_accept = cls(
            surface=surface,
            acceptances=acceptances,
            acceptance_method=acceptance_method,
        )

        return member_terms_accept
