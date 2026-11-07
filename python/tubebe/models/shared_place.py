# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.shared_place_kind import SharedPlaceKind, check_shared_place_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="SharedPlace")


@_attrs_define
class SharedPlace:
    kind: SharedPlaceKind | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    gln: str | Unset = UNSET
    town: str | Unset = UNSET
    country: str | Unset = UNSET
    port: str | Unset = UNSET
    origin_kind: str | Unset = UNSET
    producer_type: str | Unset = UNSET
    county: str | Unset = UNSET
    ggn: str | Unset = UNSET
    """ Only a group's or company's GGN, or an individual's with their recorded agreement. """
    reference: str | Unset = UNSET
    area_hectares: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        id = self.id

        name = self.name

        gln = self.gln

        town = self.town

        country = self.country

        port = self.port

        origin_kind = self.origin_kind

        producer_type = self.producer_type

        county = self.county

        ggn = self.ggn

        reference = self.reference

        area_hectares = self.area_hectares

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if gln is not UNSET:
            field_dict["gln"] = gln
        if town is not UNSET:
            field_dict["town"] = town
        if country is not UNSET:
            field_dict["country"] = country
        if port is not UNSET:
            field_dict["port"] = port
        if origin_kind is not UNSET:
            field_dict["origin_kind"] = origin_kind
        if producer_type is not UNSET:
            field_dict["producer_type"] = producer_type
        if county is not UNSET:
            field_dict["county"] = county
        if ggn is not UNSET:
            field_dict["ggn"] = ggn
        if reference is not UNSET:
            field_dict["reference"] = reference
        if area_hectares is not UNSET:
            field_dict["area_hectares"] = area_hectares

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: SharedPlaceKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_shared_place_kind(_kind)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        gln = d.pop("gln", UNSET)

        town = d.pop("town", UNSET)

        country = d.pop("country", UNSET)

        port = d.pop("port", UNSET)

        origin_kind = d.pop("origin_kind", UNSET)

        producer_type = d.pop("producer_type", UNSET)

        county = d.pop("county", UNSET)

        ggn = d.pop("ggn", UNSET)

        reference = d.pop("reference", UNSET)

        area_hectares = d.pop("area_hectares", UNSET)

        shared_place = cls(
            kind=kind,
            id=id,
            name=name,
            gln=gln,
            town=town,
            country=country,
            port=port,
            origin_kind=origin_kind,
            producer_type=producer_type,
            county=county,
            ggn=ggn,
            reference=reference,
            area_hectares=area_hectares,
        )

        return shared_place
