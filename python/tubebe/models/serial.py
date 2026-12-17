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

from ..models.serial_state import SerialState, check_serial_state
from ..types import UNSET, Unset

T = TypeVar("T", bound="Serial")


@_attrs_define
class Serial:
    """One serialised unit (SGTIN). Its Digital Link carries batch and expiry once commissioned."""

    object_: Literal["serial"]
    gtin: str
    serial: str
    """ A GS1 AI (10) or (21) value: 1 to 20 characters of GS1 AI encodable character set 82. """
    state: SerialState
    digital_link: str
    """ GS1 Digital Link URI on verify.tubebe.africa, for the label QR code. """
    batch: None | str | Unset = UNSET
    expiry: datetime.date | None | Unset = UNSET
    commissioned_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        gtin = self.gtin

        serial = self.serial

        state: str = self.state

        digital_link = self.digital_link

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

        commissioned_at: None | str | Unset
        if isinstance(self.commissioned_at, Unset):
            commissioned_at = UNSET
        elif isinstance(self.commissioned_at, datetime.datetime):
            commissioned_at = self.commissioned_at.isoformat()
        else:
            commissioned_at = self.commissioned_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "gtin": gtin,
                "serial": serial,
                "state": state,
                "digital_link": digital_link,
            }
        )
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry is not UNSET:
            field_dict["expiry"] = expiry
        if commissioned_at is not UNSET:
            field_dict["commissioned_at"] = commissioned_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["serial"], d.pop("object"))
        if object_ != "serial":
            raise ValueError(f"object must match const 'serial', got '{object_}'")

        gtin = d.pop("gtin")

        serial = d.pop("serial")

        state = check_serial_state(d.pop("state"))

        digital_link = d.pop("digital_link")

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

        def _parse_commissioned_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                commissioned_at_type_0 = datetime.datetime.fromisoformat(data)

                return commissioned_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        commissioned_at = _parse_commissioned_at(d.pop("commissioned_at", UNSET))

        serial = cls(
            object_=object_,
            gtin=gtin,
            serial=serial,
            state=state,
            digital_link=digital_link,
            batch=batch,
            expiry=expiry,
            commissioned_at=commissioned_at,
        )

        serial.additional_properties = d
        return serial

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
