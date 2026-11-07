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

from ..models.origin_kind import OriginKind, check_origin_kind
from ..models.origin_producer_type import OriginProducerType, check_origin_producer_type
from ..models.origin_status import OriginStatus, check_origin_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.origin_geo_type_0 import OriginGeoType0
    from ..models.origin_ggn_share_consent_type_0 import OriginGgnShareConsentType0


T = TypeVar("T", bound="Origin")


@_attrs_define
class Origin:
    """A farm, outgrower or collection centre that is not a Tubebe participant. A smallholder is a person: the producer's
    name, the farm's coordinates and an individual's GGN are personal data (C3), never shown to a buyer; an individual's
    GGN reaches a buyer only once the producer's agreement is recorded (ggn_share_consent).

    """

    id: str
    object_: Literal["origin"]
    kind: OriginKind
    name: str
    producer_type: OriginProducerType
    country: str
    ggn_shown_to_buyers: bool
    status: OriginStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    producer_reference: None | str | Unset = UNSET
    producer_name: None | str | Unset = UNSET
    county: None | str | Unset = UNSET
    ggn: None | str | Unset = UNSET
    ggn_share_consent: None | OriginGgnShareConsentType0 | Unset = UNSET
    area_hectares: None | str | Unset = UNSET
    geo: None | OriginGeoType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.origin_geo_type_0 import OriginGeoType0
        from ..models.origin_ggn_share_consent_type_0 import (
            OriginGgnShareConsentType0,
        )

        id = self.id

        object_ = self.object_

        kind: str = self.kind

        name = self.name

        producer_type: str = self.producer_type

        country = self.country

        ggn_shown_to_buyers = self.ggn_shown_to_buyers

        status: str = self.status

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        producer_reference: None | str | Unset
        if isinstance(self.producer_reference, Unset):
            producer_reference = UNSET
        else:
            producer_reference = self.producer_reference

        producer_name: None | str | Unset
        if isinstance(self.producer_name, Unset):
            producer_name = UNSET
        else:
            producer_name = self.producer_name

        county: None | str | Unset
        if isinstance(self.county, Unset):
            county = UNSET
        else:
            county = self.county

        ggn: None | str | Unset
        if isinstance(self.ggn, Unset):
            ggn = UNSET
        else:
            ggn = self.ggn

        ggn_share_consent: dict[str, Any] | None | Unset
        if isinstance(self.ggn_share_consent, Unset):
            ggn_share_consent = UNSET
        elif isinstance(self.ggn_share_consent, OriginGgnShareConsentType0):
            ggn_share_consent = self.ggn_share_consent.to_dict()
        else:
            ggn_share_consent = self.ggn_share_consent

        area_hectares: None | str | Unset
        if isinstance(self.area_hectares, Unset):
            area_hectares = UNSET
        else:
            area_hectares = self.area_hectares

        geo: dict[str, Any] | None | Unset
        if isinstance(self.geo, Unset):
            geo = UNSET
        elif isinstance(self.geo, OriginGeoType0):
            geo = self.geo.to_dict()
        else:
            geo = self.geo

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "kind": kind,
                "name": name,
                "producer_type": producer_type,
                "country": country,
                "ggn_shown_to_buyers": ggn_shown_to_buyers,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if producer_reference is not UNSET:
            field_dict["producer_reference"] = producer_reference
        if producer_name is not UNSET:
            field_dict["producer_name"] = producer_name
        if county is not UNSET:
            field_dict["county"] = county
        if ggn is not UNSET:
            field_dict["ggn"] = ggn
        if ggn_share_consent is not UNSET:
            field_dict["ggn_share_consent"] = ggn_share_consent
        if area_hectares is not UNSET:
            field_dict["area_hectares"] = area_hectares
        if geo is not UNSET:
            field_dict["geo"] = geo

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.origin_geo_type_0 import OriginGeoType0
        from ..models.origin_ggn_share_consent_type_0 import (
            OriginGgnShareConsentType0,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["origin"], d.pop("object"))
        if object_ != "origin":
            raise ValueError(f"object must match const 'origin', got '{object_}'")

        kind = check_origin_kind(d.pop("kind"))

        name = d.pop("name")

        producer_type = check_origin_producer_type(d.pop("producer_type"))

        country = d.pop("country")

        ggn_shown_to_buyers = d.pop("ggn_shown_to_buyers")

        status = check_origin_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_producer_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        producer_reference = _parse_producer_reference(
            d.pop("producer_reference", UNSET)
        )

        def _parse_producer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        producer_name = _parse_producer_name(d.pop("producer_name", UNSET))

        def _parse_county(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        county = _parse_county(d.pop("county", UNSET))

        def _parse_ggn(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ggn = _parse_ggn(d.pop("ggn", UNSET))

        def _parse_ggn_share_consent(
            data: object,
        ) -> None | OriginGgnShareConsentType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ggn_share_consent_type_0 = OriginGgnShareConsentType0.from_dict(data)

                return ggn_share_consent_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OriginGgnShareConsentType0 | Unset, data)

        ggn_share_consent = _parse_ggn_share_consent(d.pop("ggn_share_consent", UNSET))

        def _parse_area_hectares(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        area_hectares = _parse_area_hectares(d.pop("area_hectares", UNSET))

        def _parse_geo(data: object) -> None | OriginGeoType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                geo_type_0 = OriginGeoType0.from_dict(data)

                return geo_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OriginGeoType0 | Unset, data)

        geo = _parse_geo(d.pop("geo", UNSET))

        origin = cls(
            id=id,
            object_=object_,
            kind=kind,
            name=name,
            producer_type=producer_type,
            country=country,
            ggn_shown_to_buyers=ggn_shown_to_buyers,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            producer_reference=producer_reference,
            producer_name=producer_name,
            county=county,
            ggn=ggn,
            ggn_share_consent=ggn_share_consent,
            area_hectares=area_hectares,
            geo=geo,
        )

        origin.additional_properties = d
        return origin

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
