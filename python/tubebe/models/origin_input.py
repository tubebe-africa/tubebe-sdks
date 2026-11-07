# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.origin_input_kind import OriginInputKind, check_origin_input_kind
from ..models.origin_input_producer_type import (
    OriginInputProducerType,
    check_origin_input_producer_type,
)
from ..models.origin_input_status import OriginInputStatus, check_origin_input_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.origin_input_geo import OriginInputGeo


T = TypeVar("T", bound="OriginInput")


@_attrs_define
class OriginInput:
    kind: OriginInputKind | Unset = UNSET
    name: str | Unset = UNSET
    producer_reference: str | Unset = UNSET
    producer_name: str | Unset = UNSET
    producer_type: OriginInputProducerType | Unset = UNSET
    """ Default: individual for an outgrower, group for a group or collection centre, company for an own farm. """
    county: str | Unset = UNSET
    country: str | Unset = UNSET
    ggn: str | Unset = UNSET
    ggn_share_consent: bool | Unset = UNSET
    """ The individual producer agreed to their GGN being shown to buyers (true needs ggn_share_consent_reference);
    false withdraws it. """
    ggn_share_consent_reference: str | Unset = UNSET
    area_hectares: str | Unset = UNSET
    """ A decimal number as a string (never a float). Readings also accept a JSON number. """
    geo: OriginInputGeo | Unset = UNSET
    status: OriginInputStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        name = self.name

        producer_reference = self.producer_reference

        producer_name = self.producer_name

        producer_type: str | Unset = UNSET
        if not isinstance(self.producer_type, Unset):
            producer_type = self.producer_type

        county = self.county

        country = self.country

        ggn = self.ggn

        ggn_share_consent = self.ggn_share_consent

        ggn_share_consent_reference = self.ggn_share_consent_reference

        area_hectares = self.area_hectares

        geo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.geo, Unset):
            geo = self.geo.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if name is not UNSET:
            field_dict["name"] = name
        if producer_reference is not UNSET:
            field_dict["producer_reference"] = producer_reference
        if producer_name is not UNSET:
            field_dict["producer_name"] = producer_name
        if producer_type is not UNSET:
            field_dict["producer_type"] = producer_type
        if county is not UNSET:
            field_dict["county"] = county
        if country is not UNSET:
            field_dict["country"] = country
        if ggn is not UNSET:
            field_dict["ggn"] = ggn
        if ggn_share_consent is not UNSET:
            field_dict["ggn_share_consent"] = ggn_share_consent
        if ggn_share_consent_reference is not UNSET:
            field_dict["ggn_share_consent_reference"] = ggn_share_consent_reference
        if area_hectares is not UNSET:
            field_dict["area_hectares"] = area_hectares
        if geo is not UNSET:
            field_dict["geo"] = geo
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.origin_input_geo import OriginInputGeo

        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: OriginInputKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_origin_input_kind(_kind)

        name = d.pop("name", UNSET)

        producer_reference = d.pop("producer_reference", UNSET)

        producer_name = d.pop("producer_name", UNSET)

        _producer_type = d.pop("producer_type", UNSET)
        producer_type: OriginInputProducerType | Unset
        if isinstance(_producer_type, Unset):
            producer_type = UNSET
        else:
            producer_type = check_origin_input_producer_type(_producer_type)

        county = d.pop("county", UNSET)

        country = d.pop("country", UNSET)

        ggn = d.pop("ggn", UNSET)

        ggn_share_consent = d.pop("ggn_share_consent", UNSET)

        ggn_share_consent_reference = d.pop("ggn_share_consent_reference", UNSET)

        area_hectares = d.pop("area_hectares", UNSET)

        _geo = d.pop("geo", UNSET)
        geo: OriginInputGeo | Unset
        if isinstance(_geo, Unset):
            geo = UNSET
        else:
            geo = OriginInputGeo.from_dict(_geo)

        _status = d.pop("status", UNSET)
        status: OriginInputStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_origin_input_status(_status)

        origin_input = cls(
            kind=kind,
            name=name,
            producer_reference=producer_reference,
            producer_name=producer_name,
            producer_type=producer_type,
            county=county,
            country=country,
            ggn=ggn,
            ggn_share_consent=ggn_share_consent,
            ggn_share_consent_reference=ggn_share_consent_reference,
            area_hectares=area_hectares,
            geo=geo,
            status=status,
        )

        return origin_input
