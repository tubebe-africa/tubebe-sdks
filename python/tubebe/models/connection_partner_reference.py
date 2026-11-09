# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConnectionPartnerReference")


@_attrs_define
class ConnectionPartnerReference:
    """One of the partner's own numbers and the Tubebe ID or GS1 key it stands for (at least one)."""

    partner_ref: str
    tubebe_id: str | Unset = UNSET
    gln: str | Unset = UNSET
    """ Parties and locations. """
    gtin: str | Unset = UNSET
    """ Products. """
    note: str | Unset = UNSET
    individual_name_consent: bool | Unset = UNSET
    """ Parties only, with tubebe_id (422 otherwise): the organisation records that it has the consent of this
    party, an individual or a sole trader, to put its name (C3 personal data) in the partner's documents. The
    mapping engine renders such a party only when this is true; false or absent refuses the document with
    individual_party_not_consented (Go, TypeScript and Python engines alike). """

    def to_dict(self) -> dict[str, Any]:
        partner_ref = self.partner_ref

        tubebe_id = self.tubebe_id

        gln = self.gln

        gtin = self.gtin

        note = self.note

        individual_name_consent = self.individual_name_consent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "partner_ref": partner_ref,
            }
        )
        if tubebe_id is not UNSET:
            field_dict["tubebe_id"] = tubebe_id
        if gln is not UNSET:
            field_dict["gln"] = gln
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if note is not UNSET:
            field_dict["note"] = note
        if individual_name_consent is not UNSET:
            field_dict["individual_name_consent"] = individual_name_consent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        partner_ref = d.pop("partner_ref")

        tubebe_id = d.pop("tubebe_id", UNSET)

        gln = d.pop("gln", UNSET)

        gtin = d.pop("gtin", UNSET)

        note = d.pop("note", UNSET)

        individual_name_consent = d.pop("individual_name_consent", UNSET)

        connection_partner_reference = cls(
            partner_ref=partner_ref,
            tubebe_id=tubebe_id,
            gln=gln,
            gtin=gtin,
            note=note,
            individual_name_consent=individual_name_consent,
        )

        return connection_partner_reference
