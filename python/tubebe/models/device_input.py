# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.device_input_status import DeviceInputStatus, check_device_input_status
from ..models.device_kind import DeviceKind, check_device_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceInput")


@_attrs_define
class DeviceInput:
    """Register (kind, vendor and serial required; they never change) or change a device."""

    kind: DeviceKind | Unset = UNSET
    vendor: str | Unset = UNSET
    model: str | Unset = UNSET
    serial: str | Unset = UNSET
    label: str | Unset = UNSET
    reporting_interval_seconds: int | Unset = UNSET
    silent_after_minutes: int | Unset = UNSET
    calibrated_on: datetime.date | Unset = UNSET
    calibration_due: datetime.date | Unset = UNSET
    calibration_certificate_number: str | Unset = UNSET
    status: DeviceInputStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        vendor = self.vendor

        model = self.model

        serial = self.serial

        label = self.label

        reporting_interval_seconds = self.reporting_interval_seconds

        silent_after_minutes = self.silent_after_minutes

        calibrated_on: str | Unset = UNSET
        if not isinstance(self.calibrated_on, Unset):
            calibrated_on = self.calibrated_on.isoformat()

        calibration_due: str | Unset = UNSET
        if not isinstance(self.calibration_due, Unset):
            calibration_due = self.calibration_due.isoformat()

        calibration_certificate_number = self.calibration_certificate_number

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model
        if serial is not UNSET:
            field_dict["serial"] = serial
        if label is not UNSET:
            field_dict["label"] = label
        if reporting_interval_seconds is not UNSET:
            field_dict["reporting_interval_seconds"] = reporting_interval_seconds
        if silent_after_minutes is not UNSET:
            field_dict["silent_after_minutes"] = silent_after_minutes
        if calibrated_on is not UNSET:
            field_dict["calibrated_on"] = calibrated_on
        if calibration_due is not UNSET:
            field_dict["calibration_due"] = calibration_due
        if calibration_certificate_number is not UNSET:
            field_dict["calibration_certificate_number"] = (
                calibration_certificate_number
            )
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: DeviceKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_device_kind(_kind)

        vendor = d.pop("vendor", UNSET)

        model = d.pop("model", UNSET)

        serial = d.pop("serial", UNSET)

        label = d.pop("label", UNSET)

        reporting_interval_seconds = d.pop("reporting_interval_seconds", UNSET)

        silent_after_minutes = d.pop("silent_after_minutes", UNSET)

        _calibrated_on = d.pop("calibrated_on", UNSET)
        calibrated_on: datetime.date | Unset
        if isinstance(_calibrated_on, Unset):
            calibrated_on = UNSET
        else:
            calibrated_on = datetime.date.fromisoformat(_calibrated_on)

        _calibration_due = d.pop("calibration_due", UNSET)
        calibration_due: datetime.date | Unset
        if isinstance(_calibration_due, Unset):
            calibration_due = UNSET
        else:
            calibration_due = datetime.date.fromisoformat(_calibration_due)

        calibration_certificate_number = d.pop("calibration_certificate_number", UNSET)

        _status = d.pop("status", UNSET)
        status: DeviceInputStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_device_input_status(_status)

        device_input = cls(
            kind=kind,
            vendor=vendor,
            model=model,
            serial=serial,
            label=label,
            reporting_interval_seconds=reporting_interval_seconds,
            silent_after_minutes=silent_after_minutes,
            calibrated_on=calibrated_on,
            calibration_due=calibration_due,
            calibration_certificate_number=calibration_certificate_number,
            status=status,
        )

        return device_input
