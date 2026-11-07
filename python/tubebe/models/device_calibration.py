# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.device_calibration_status import (
    DeviceCalibrationStatus,
    check_device_calibration_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceCalibration")


@_attrs_define
class DeviceCalibration:
    calibrated_on: datetime.date | None | Unset = UNSET
    due: datetime.date | None | Unset = UNSET
    certificate_number: None | str | Unset = UNSET
    file_id: None | str | Unset = UNSET
    status: DeviceCalibrationStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        calibrated_on: None | str | Unset
        if isinstance(self.calibrated_on, Unset):
            calibrated_on = UNSET
        elif isinstance(self.calibrated_on, datetime.date):
            calibrated_on = self.calibrated_on.isoformat()
        else:
            calibrated_on = self.calibrated_on

        due: None | str | Unset
        if isinstance(self.due, Unset):
            due = UNSET
        elif isinstance(self.due, datetime.date):
            due = self.due.isoformat()
        else:
            due = self.due

        certificate_number: None | str | Unset
        if isinstance(self.certificate_number, Unset):
            certificate_number = UNSET
        else:
            certificate_number = self.certificate_number

        file_id: None | str | Unset
        if isinstance(self.file_id, Unset):
            file_id = UNSET
        else:
            file_id = self.file_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if calibrated_on is not UNSET:
            field_dict["calibrated_on"] = calibrated_on
        if due is not UNSET:
            field_dict["due"] = due
        if certificate_number is not UNSET:
            field_dict["certificate_number"] = certificate_number
        if file_id is not UNSET:
            field_dict["file_id"] = file_id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_calibrated_on(data: object) -> datetime.date | None | Unset:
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

        calibrated_on = _parse_calibrated_on(d.pop("calibrated_on", UNSET))

        def _parse_due(data: object) -> datetime.date | None | Unset:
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

        due = _parse_due(d.pop("due", UNSET))

        def _parse_certificate_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        certificate_number = _parse_certificate_number(
            d.pop("certificate_number", UNSET)
        )

        def _parse_file_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_id = _parse_file_id(d.pop("file_id", UNSET))

        _status = d.pop("status", UNSET)
        status: DeviceCalibrationStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_device_calibration_status(_status)

        device_calibration = cls(
            calibrated_on=calibrated_on,
            due=due,
            certificate_number=certificate_number,
            file_id=file_id,
            status=status,
        )

        device_calibration.additional_properties = d
        return device_calibration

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
