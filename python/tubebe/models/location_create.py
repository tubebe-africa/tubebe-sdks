# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.location_create_kind import LocationCreateKind, check_location_create_kind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_fields import CustomFields
    from ..models.geo_point import GeoPoint
    from ..models.metadata import Metadata
    from ..models.postal_address import PostalAddress


T = TypeVar("T", bound="LocationCreate")


@_attrs_define
class LocationCreate:
    name: str
    kind: LocationCreateKind
    gln: str | Unset = UNSET
    address: PostalAddress | Unset = UNSET
    geo: GeoPoint | Unset = UNSET
    kra_branch_id: str | Unset = UNSET
    """ KRA eTIMS branch ID (bhfId); 00 is the head office. """
    time_zone: str | Unset = UNSET
    """ IANA time zone name. Default Africa/Nairobi. """
    custom_fields: CustomFields | Unset = UNSET
    """ Namespaced custom fields (`<namespace>.<field>`), typed and validated against the organisation's
    definitions. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        kind: str = self.kind

        gln = self.gln

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        geo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.geo, Unset):
            geo = self.geo.to_dict()

        kra_branch_id = self.kra_branch_id

        time_zone = self.time_zone

        custom_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = self.custom_fields.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "kind": kind,
            }
        )
        if gln is not UNSET:
            field_dict["gln"] = gln
        if address is not UNSET:
            field_dict["address"] = address
        if geo is not UNSET:
            field_dict["geo"] = geo
        if kra_branch_id is not UNSET:
            field_dict["kra_branch_id"] = kra_branch_id
        if time_zone is not UNSET:
            field_dict["time_zone"] = time_zone
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custom_fields import CustomFields
        from ..models.geo_point import GeoPoint
        from ..models.metadata import Metadata
        from ..models.postal_address import PostalAddress

        d = dict(src_dict)
        name = d.pop("name")

        kind = check_location_create_kind(d.pop("kind"))

        gln = d.pop("gln", UNSET)

        _address = d.pop("address", UNSET)
        address: PostalAddress | Unset
        if isinstance(_address, Unset):
            address = UNSET
        else:
            address = PostalAddress.from_dict(_address)

        _geo = d.pop("geo", UNSET)
        geo: GeoPoint | Unset
        if isinstance(_geo, Unset):
            geo = UNSET
        else:
            geo = GeoPoint.from_dict(_geo)

        kra_branch_id = d.pop("kra_branch_id", UNSET)

        time_zone = d.pop("time_zone", UNSET)

        _custom_fields = d.pop("custom_fields", UNSET)
        custom_fields: CustomFields | Unset
        if isinstance(_custom_fields, Unset):
            custom_fields = UNSET
        else:
            custom_fields = CustomFields.from_dict(_custom_fields)

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

        location_create = cls(
            name=name,
            kind=kind,
            gln=gln,
            address=address,
            geo=geo,
            kra_branch_id=kra_branch_id,
            time_zone=time_zone,
            custom_fields=custom_fields,
            metadata=metadata,
        )

        location_create.additional_properties = d
        return location_create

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
