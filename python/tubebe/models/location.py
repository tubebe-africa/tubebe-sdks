# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.location_kind import LocationKind, check_location_kind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_fields import CustomFields
    from ..models.geo_point import GeoPoint
    from ..models.metadata import Metadata
    from ..models.postal_address import PostalAddress


T = TypeVar("T", bound="Location")


@_attrs_define
class Location:
    id: str
    object_: Literal["location"]
    organization_id: str
    name: str
    kind: LocationKind
    created_at: datetime.datetime
    gln: str | Unset = UNSET
    address: PostalAddress | Unset = UNSET
    geo: GeoPoint | Unset = UNSET
    kra_branch_id: str | Unset = UNSET
    """ KRA eTIMS branch ID (bhfId); 00 is the head office. """
    time_zone: str | Unset = UNSET
    """ IANA time zone name. Default Africa/Nairobi. """
    trade_address: str | Unset = UNSET
    """ Location Trade Address, e.g. acme.nbi-dc@tubebe. """
    custom_fields: CustomFields | Unset = UNSET
    """ Namespaced custom fields (`<namespace>.<field>`), typed and validated against the organisation's
    definitions. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        organization_id = self.organization_id

        name = self.name

        kind: str = self.kind

        created_at = self.created_at.isoformat()

        gln = self.gln

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        geo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.geo, Unset):
            geo = self.geo.to_dict()

        kra_branch_id = self.kra_branch_id

        time_zone = self.time_zone

        trade_address = self.trade_address

        custom_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = self.custom_fields.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "organization_id": organization_id,
                "name": name,
                "kind": kind,
                "created_at": created_at,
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
        if trade_address is not UNSET:
            field_dict["trade_address"] = trade_address
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custom_fields import CustomFields
        from ..models.geo_point import GeoPoint
        from ..models.metadata import Metadata
        from ..models.postal_address import PostalAddress

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["location"], d.pop("object"))
        if object_ != "location":
            raise ValueError(f"object must match const 'location', got '{object_}'")

        organization_id = d.pop("organization_id")

        name = d.pop("name")

        kind = check_location_kind(d.pop("kind"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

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

        trade_address = d.pop("trade_address", UNSET)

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

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        location = cls(
            id=id,
            object_=object_,
            organization_id=organization_id,
            name=name,
            kind=kind,
            created_at=created_at,
            gln=gln,
            address=address,
            geo=geo,
            kra_branch_id=kra_branch_id,
            time_zone=time_zone,
            trade_address=trade_address,
            custom_fields=custom_fields,
            metadata=metadata,
            updated_at=updated_at,
        )

        location.additional_properties = d
        return location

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
