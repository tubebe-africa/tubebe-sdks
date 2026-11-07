# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.geo_point import GeoPoint


T = TypeVar("T", bound="ProofOfDelivery")


@_attrs_define
class ProofOfDelivery:
    """Evidence captured at handover. At least one proof method is required; the consignee's delivery code (otp) is the
    strongest and the preferred one (DS-021).

    """

    otp: str | Unset = UNSET
    """ The 6-digit delivery code the receiver gives the driver (GET /shipments/{id}/delivery-code). Tubebe checks
    it; 5 wrong codes in an hour lock it for the shipment. """
    otp_verified: bool | Unset = UNSET
    """ Set by Tubebe when proof.otp matched the shipment's delivery code. """
    receiver_name: str | Unset = UNSET
    signature_file_id: str | Unset = UNSET
    """ A file you uploaded with purpose delivery_signature (POST /files), not cited before. """
    photo_file_ids: list[str] | Unset = UNSET
    """ Files you uploaded with purpose delivery_photo (POST /files), not cited before. """
    geo: GeoPoint | Unset = UNSET
    within_geofence: bool | Unset = UNSET
    """ Computed against the destination location, or receiver_location_id when given. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        otp = self.otp

        otp_verified = self.otp_verified

        receiver_name = self.receiver_name

        signature_file_id = self.signature_file_id

        photo_file_ids: list[str] | Unset = UNSET
        if not isinstance(self.photo_file_ids, Unset):
            photo_file_ids = self.photo_file_ids

        geo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.geo, Unset):
            geo = self.geo.to_dict()

        within_geofence = self.within_geofence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if otp is not UNSET:
            field_dict["otp"] = otp
        if otp_verified is not UNSET:
            field_dict["otp_verified"] = otp_verified
        if receiver_name is not UNSET:
            field_dict["receiver_name"] = receiver_name
        if signature_file_id is not UNSET:
            field_dict["signature_file_id"] = signature_file_id
        if photo_file_ids is not UNSET:
            field_dict["photo_file_ids"] = photo_file_ids
        if geo is not UNSET:
            field_dict["geo"] = geo
        if within_geofence is not UNSET:
            field_dict["within_geofence"] = within_geofence

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.geo_point import GeoPoint

        d = dict(src_dict)
        otp = d.pop("otp", UNSET)

        otp_verified = d.pop("otp_verified", UNSET)

        receiver_name = d.pop("receiver_name", UNSET)

        signature_file_id = d.pop("signature_file_id", UNSET)

        photo_file_ids = cast(list[str], d.pop("photo_file_ids", UNSET))

        _geo = d.pop("geo", UNSET)
        geo: GeoPoint | Unset
        if isinstance(_geo, Unset):
            geo = UNSET
        else:
            geo = GeoPoint.from_dict(_geo)

        within_geofence = d.pop("within_geofence", UNSET)

        proof_of_delivery = cls(
            otp=otp,
            otp_verified=otp_verified,
            receiver_name=receiver_name,
            signature_file_id=signature_file_id,
            photo_file_ids=photo_file_ids,
            geo=geo,
            within_geofence=within_geofence,
        )

        proof_of_delivery.additional_properties = d
        return proof_of_delivery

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
