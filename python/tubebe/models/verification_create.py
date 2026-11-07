# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.verification_create_purpose import (
    VerificationCreatePurpose,
    check_verification_create_purpose,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="VerificationCreate")


@_attrs_define
class VerificationCreate:
    """Send the scanned code, or the GTIN and serial (with batch and expiry when the pack shows them), not both."""

    purpose: VerificationCreatePurpose
    """ dispensing: a valid result decommissions the pack as dispensed. """
    code: str | Unset = UNSET
    """ As scanned: a GS1 Digital Link URI, or a GS1 element string (with or without a symbology identifier;
    variable-length values ended by GS), or the human-readable form with AIs in parentheses. """
    gtin: str | Unset = UNSET
    serial: str | Unset = UNSET
    """ A GS1 AI (10) or (21) value: 1 to 20 characters of GS1 AI encodable character set 82. """
    batch: str | Unset = UNSET
    """ A GS1 AI (10) or (21) value: 1 to 20 characters of GS1 AI encodable character set 82. """
    expiry: datetime.date | Unset = UNSET
    location_id: str | Unset = UNSET
    """ Where you verified: one of your own locations. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        purpose: str = self.purpose

        code = self.code

        gtin = self.gtin

        serial = self.serial

        batch = self.batch

        expiry: str | Unset = UNSET
        if not isinstance(self.expiry, Unset):
            expiry = self.expiry.isoformat()

        location_id = self.location_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "purpose": purpose,
            }
        )
        if code is not UNSET:
            field_dict["code"] = code
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if serial is not UNSET:
            field_dict["serial"] = serial
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry is not UNSET:
            field_dict["expiry"] = expiry
        if location_id is not UNSET:
            field_dict["location_id"] = location_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        purpose = check_verification_create_purpose(d.pop("purpose"))

        code = d.pop("code", UNSET)

        gtin = d.pop("gtin", UNSET)

        serial = d.pop("serial", UNSET)

        batch = d.pop("batch", UNSET)

        _expiry = d.pop("expiry", UNSET)
        expiry: datetime.date | Unset
        if isinstance(_expiry, Unset):
            expiry = UNSET
        else:
            expiry = datetime.date.fromisoformat(_expiry)

        location_id = d.pop("location_id", UNSET)

        verification_create = cls(
            purpose=purpose,
            code=code,
            gtin=gtin,
            serial=serial,
            batch=batch,
            expiry=expiry,
            location_id=location_id,
        )

        verification_create.additional_properties = d
        return verification_create

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
