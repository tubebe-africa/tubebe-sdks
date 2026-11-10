# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.terms_acceptance_method import (
    TermsAcceptanceMethod,
    check_terms_acceptance_method,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.terms_acceptance_input import TermsAcceptanceInput


T = TypeVar("T", bound="InvitationAccept")


@_attrs_define
class InvitationAccept:
    token: str
    """ The token from the invitation link (after #token=). """
    acceptances: list[TermsAcceptanceInput] | Unset = UNSET
    """ The documents accepted with the invitation (agreement register gap G-b): each one GET /terms/required lists,
    at its current version. Required while any is listed (422 acceptances must_include_<document>; an earlier
    version not_current), refused when none is (not_required), checked before anything is used up. """
    acceptance_method: TermsAcceptanceMethod | Unset = UNSET
    """ How the documents were accepted. checkbox+button for the apps' unticked box and button; api otherwise. """

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        acceptances: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.acceptances, Unset):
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
                "token": token,
            }
        )
        if acceptances is not UNSET:
            field_dict["acceptances"] = acceptances
        if acceptance_method is not UNSET:
            field_dict["acceptance_method"] = acceptance_method

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.terms_acceptance_input import (
            TermsAcceptanceInput,
        )

        d = dict(src_dict)
        token = d.pop("token")

        _acceptances = d.pop("acceptances", UNSET)
        acceptances: list[TermsAcceptanceInput] | Unset = UNSET
        if _acceptances is not UNSET:
            acceptances = []
            for acceptances_item_data in _acceptances:
                acceptances_item = TermsAcceptanceInput.from_dict(acceptances_item_data)

                acceptances.append(acceptances_item)

        _acceptance_method = d.pop("acceptance_method", UNSET)
        acceptance_method: TermsAcceptanceMethod | Unset
        if isinstance(_acceptance_method, Unset):
            acceptance_method = UNSET
        else:
            acceptance_method = check_terms_acceptance_method(_acceptance_method)

        invitation_accept = cls(
            token=token,
            acceptances=acceptances,
            acceptance_method=acceptance_method,
        )

        return invitation_accept
