# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.handling_unit_2_contents_item_kind import (
    HandlingUnit2ContentsItemKind,
    check_handling_unit_2_contents_item_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="HandlingUnit2ContentsItem")


@_attrs_define
class HandlingUnit2ContentsItem:
    kind: HandlingUnit2ContentsItemKind | Unset = UNSET
    parent_sscc: str | Unset = UNSET
    level: int | Unset = UNSET
    gtin: None | str | Unset = UNSET
    serial: None | str | Unset = UNSET
    sscc: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    batch: None | str | Unset = UNSET
    expiry: datetime.date | None | Unset = UNSET
    lot_id: None | str | Unset = UNSET
    packed_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        parent_sscc = self.parent_sscc

        level = self.level

        gtin: None | str | Unset
        if isinstance(self.gtin, Unset):
            gtin = UNSET
        else:
            gtin = self.gtin

        serial: None | str | Unset
        if isinstance(self.serial, Unset):
            serial = UNSET
        else:
            serial = self.serial

        sscc: None | str | Unset
        if isinstance(self.sscc, Unset):
            sscc = UNSET
        else:
            sscc = self.sscc

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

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

        lot_id: None | str | Unset
        if isinstance(self.lot_id, Unset):
            lot_id = UNSET
        else:
            lot_id = self.lot_id

        packed_at: str | Unset = UNSET
        if not isinstance(self.packed_at, Unset):
            packed_at = self.packed_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if parent_sscc is not UNSET:
            field_dict["parent_sscc"] = parent_sscc
        if level is not UNSET:
            field_dict["level"] = level
        if gtin is not UNSET:
            field_dict["gtin"] = gtin
        if serial is not UNSET:
            field_dict["serial"] = serial
        if sscc is not UNSET:
            field_dict["sscc"] = sscc
        if state is not UNSET:
            field_dict["state"] = state
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry is not UNSET:
            field_dict["expiry"] = expiry
        if lot_id is not UNSET:
            field_dict["lot_id"] = lot_id
        if packed_at is not UNSET:
            field_dict["packed_at"] = packed_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: HandlingUnit2ContentsItemKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_handling_unit_2_contents_item_kind(_kind)

        parent_sscc = d.pop("parent_sscc", UNSET)

        level = d.pop("level", UNSET)

        def _parse_gtin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gtin = _parse_gtin(d.pop("gtin", UNSET))

        def _parse_serial(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        serial = _parse_serial(d.pop("serial", UNSET))

        def _parse_sscc(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sscc = _parse_sscc(d.pop("sscc", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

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
                componentsschemas_nullable_date_type_0 = datetime.date.fromisoformat(
                    data
                )

                return componentsschemas_nullable_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        expiry = _parse_expiry(d.pop("expiry", UNSET))

        def _parse_lot_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_id = _parse_lot_id(d.pop("lot_id", UNSET))

        _packed_at = d.pop("packed_at", UNSET)
        packed_at: datetime.datetime | Unset
        if isinstance(_packed_at, Unset):
            packed_at = UNSET
        else:
            packed_at = datetime.datetime.fromisoformat(_packed_at)

        handling_unit_2_contents_item = cls(
            kind=kind,
            parent_sscc=parent_sscc,
            level=level,
            gtin=gtin,
            serial=serial,
            sscc=sscc,
            state=state,
            batch=batch,
            expiry=expiry,
            lot_id=lot_id,
            packed_at=packed_at,
        )

        handling_unit_2_contents_item.additional_properties = d
        return handling_unit_2_contents_item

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
