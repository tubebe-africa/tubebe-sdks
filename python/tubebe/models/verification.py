# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.verification_purpose import (
    VerificationPurpose,
    check_verification_purpose,
)
from ..models.verification_result import VerificationResult, check_verification_result
from ..models.verification_verdict import (
    VerificationVerdict,
    check_verification_verdict,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="Verification")


@_attrs_define
class Verification:
    """One verification of a serialised pack by a participant, with the trust engine's answer. result is the PPB response
    (valid, invalid, pending: CEO/EIU/STD/001 s2.4); verdict is what a person is shown; reasons are stable codes
    (gtin_not_serialised_here, unknown_serial, not_commissioned, voided, already_dispensed, dispensed_by_you,
    decommissioned_<reason>, recalled, batch_mismatch, expiry_mismatch, expired, duplicate_verifications,
    previously_verified_by_you); the first reason is the one that decided. batch and expiry are as presented on the pack
    (the commissioned ones are never shown). dispensed is true when this dispensing verification decommissioned the
    pack. recalled: the batch the pack was commissioned with, or the batch it shows, is under an active recall
    (recall_id); the result is invalid and the verdict do_not_use. A pack its brand owner decommissioned (destroyed,
    stolen or any other reason) is invalid and do_not_use. A dispensed pack is invalid with verdict notice
    (already_dispensed, or dispensed_by_you for the pharmacy that dispensed it); it is suspicious instead when another
    organisation verifies it for dispensing or receiving, when the batch or expiry it shows differs from the
    commissioning, or when it has been seen by too many organisations (duplicate_verifications), and do_not_use when its
    batch is recalled or it has expired (already_dispensed then follows the deciding reason).

    """

    id: str
    object_: Literal["verification"]
    gtin: str
    serial: str
    """ A GS1 AI (10) or (21) value: 1 to 20 characters of GS1 AI encodable character set 82. """
    digital_link: str
    purpose: VerificationPurpose
    result: VerificationResult
    verdict: VerificationVerdict
    reasons: list[str]
    dispensed: bool
    verifier_id: None | str
    """ The organisation that verified; null for a consumer's check (0312). """
    created_at: datetime.datetime
    batch: None | str | Unset = UNSET
    expiry: datetime.date | None | Unset = UNSET
    location_id: None | str | Unset = UNSET
    brand_id: None | str | Unset = UNSET
    """ The organisation that serialises the GTIN on Tubebe; null when none does. """
    recall_id: None | str | Unset = UNSET
    """ The active recall that made this verification do_not_use (reason recalled). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        gtin = self.gtin

        serial = self.serial

        digital_link = self.digital_link

        purpose: str = self.purpose

        result: str = self.result

        verdict: str = self.verdict

        reasons = self.reasons

        dispensed = self.dispensed

        verifier_id: None | str
        verifier_id = self.verifier_id

        created_at = self.created_at.isoformat()

        batch: None | str | Unset
        if isinstance(self.batch, Unset):
            batch = UNSET
        else:
            batch = self.batch

        expiry: None | str | Unset
        if isinstance(self.expiry, Unset):
            expiry = UNSET
        elif isinstance(self.expiry, datetime.date):
            expiry = self.expiry.isoformat()
        else:
            expiry = self.expiry

        location_id: None | str | Unset
        if isinstance(self.location_id, Unset):
            location_id = UNSET
        else:
            location_id = self.location_id

        brand_id: None | str | Unset
        if isinstance(self.brand_id, Unset):
            brand_id = UNSET
        else:
            brand_id = self.brand_id

        recall_id: None | str | Unset
        if isinstance(self.recall_id, Unset):
            recall_id = UNSET
        else:
            recall_id = self.recall_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "gtin": gtin,
                "serial": serial,
                "digital_link": digital_link,
                "purpose": purpose,
                "result": result,
                "verdict": verdict,
                "reasons": reasons,
                "dispensed": dispensed,
                "verifier_id": verifier_id,
                "created_at": created_at,
            }
        )
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry is not UNSET:
            field_dict["expiry"] = expiry
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if brand_id is not UNSET:
            field_dict["brand_id"] = brand_id
        if recall_id is not UNSET:
            field_dict["recall_id"] = recall_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["verification"], d.pop("object"))
        if object_ != "verification":
            raise ValueError(f"object must match const 'verification', got '{object_}'")

        gtin = d.pop("gtin")

        serial = d.pop("serial")

        digital_link = d.pop("digital_link")

        purpose = check_verification_purpose(d.pop("purpose"))

        result = check_verification_result(d.pop("result"))

        verdict = check_verification_verdict(d.pop("verdict"))

        reasons = cast(list[str], d.pop("reasons"))

        dispensed = d.pop("dispensed")

        def _parse_verifier_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        verifier_id = _parse_verifier_id(d.pop("verifier_id"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_batch(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        batch = _parse_batch(d.pop("batch", UNSET))

        def _parse_expiry(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expiry_type_0 = datetime.date.fromisoformat(data)

                return expiry_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        expiry = _parse_expiry(d.pop("expiry", UNSET))

        def _parse_location_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_id = _parse_location_id(d.pop("location_id", UNSET))

        def _parse_brand_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brand_id = _parse_brand_id(d.pop("brand_id", UNSET))

        def _parse_recall_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recall_id = _parse_recall_id(d.pop("recall_id", UNSET))

        verification = cls(
            id=id,
            object_=object_,
            gtin=gtin,
            serial=serial,
            digital_link=digital_link,
            purpose=purpose,
            result=result,
            verdict=verdict,
            reasons=reasons,
            dispensed=dispensed,
            verifier_id=verifier_id,
            created_at=created_at,
            batch=batch,
            expiry=expiry,
            location_id=location_id,
            brand_id=brand_id,
            recall_id=recall_id,
        )

        verification.additional_properties = d
        return verification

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
