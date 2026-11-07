# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.rfi_answers_etims_registered import (
    RfiAnswersEtimsRegistered,
    check_rfi_answers_etims_registered,
)
from ..models.rfi_answers_payment_preference import (
    RfiAnswersPaymentPreference,
    check_rfi_answers_payment_preference,
)
from ..models.rfi_role import RfiRole, check_rfi_role
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rfi_answers_roles import RfiAnswersRoles


T = TypeVar("T", bound="RfiAnswers")


@_attrs_define
class RfiAnswers:
    """The answers, in the RFI spec's field names. In a PATCH, null removes what it names."""

    join_reference: str | Unset = UNSET
    """ The Join request (set by Tubebe; never sent). """
    etims_registered: RfiAnswersEtimsRegistered | Unset = UNSET
    """ KRA eTIMS registration (Kenya). While join_cross_border_enabled is on (ADR-EXP-02), an organisation
    registered outside Kenya is not asked: the form has no such question, a submission does not need it, and an
    autosave that sends it is refused (422 not_asked). """
    payment_preference: RfiAnswersPaymentPreference | Unset = UNSET
    other_roles: list[RfiRole] | Unset = UNSET
    """ Other roles the organisation has (not the ones asked). """
    notes: str | Unset = UNSET
    """ Anything else (plain text; may name a person). """
    roles: RfiAnswersRoles | Unset = UNSET
    """ One entry per role asked. """

    def to_dict(self) -> dict[str, Any]:
        join_reference = self.join_reference

        etims_registered: str | Unset = UNSET
        if not isinstance(self.etims_registered, Unset):
            etims_registered = self.etims_registered

        payment_preference: str | Unset = UNSET
        if not isinstance(self.payment_preference, Unset):
            payment_preference = self.payment_preference

        other_roles: list[str] | Unset = UNSET
        if not isinstance(self.other_roles, Unset):
            other_roles = []
            for other_roles_item_data in self.other_roles:
                other_roles_item: str = other_roles_item_data
                other_roles.append(other_roles_item)

        notes = self.notes

        roles: dict[str, Any] | Unset = UNSET
        if not isinstance(self.roles, Unset):
            roles = self.roles.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if join_reference is not UNSET:
            field_dict["join_reference"] = join_reference
        if etims_registered is not UNSET:
            field_dict["etims_registered"] = etims_registered
        if payment_preference is not UNSET:
            field_dict["payment_preference"] = payment_preference
        if other_roles is not UNSET:
            field_dict["other_roles"] = other_roles
        if notes is not UNSET:
            field_dict["notes"] = notes
        if roles is not UNSET:
            field_dict["roles"] = roles

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rfi_answers_roles import RfiAnswersRoles

        d = dict(src_dict)
        join_reference = d.pop("join_reference", UNSET)

        _etims_registered = d.pop("etims_registered", UNSET)
        etims_registered: RfiAnswersEtimsRegistered | Unset
        if isinstance(_etims_registered, Unset):
            etims_registered = UNSET
        else:
            etims_registered = check_rfi_answers_etims_registered(_etims_registered)

        _payment_preference = d.pop("payment_preference", UNSET)
        payment_preference: RfiAnswersPaymentPreference | Unset
        if isinstance(_payment_preference, Unset):
            payment_preference = UNSET
        else:
            payment_preference = check_rfi_answers_payment_preference(
                _payment_preference
            )

        _other_roles = d.pop("other_roles", UNSET)
        other_roles: list[RfiRole] | Unset = UNSET
        if _other_roles is not UNSET:
            other_roles = []
            for other_roles_item_data in _other_roles:
                other_roles_item = check_rfi_role(other_roles_item_data)

                other_roles.append(other_roles_item)

        notes = d.pop("notes", UNSET)

        _roles = d.pop("roles", UNSET)
        roles: RfiAnswersRoles | Unset
        if isinstance(_roles, Unset):
            roles = UNSET
        else:
            roles = RfiAnswersRoles.from_dict(_roles)

        rfi_answers = cls(
            join_reference=join_reference,
            etims_registered=etims_registered,
            payment_preference=payment_preference,
            other_roles=other_roles,
            notes=notes,
            roles=roles,
        )

        return rfi_answers
