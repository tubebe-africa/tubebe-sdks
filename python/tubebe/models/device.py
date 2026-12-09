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

from ..models.device_kind import DeviceKind, check_device_kind
from ..models.device_status import DeviceStatus, check_device_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_assignment_type_0 import DeviceAssignmentType0
    from ..models.device_calibration import DeviceCalibration
    from ..models.device_last_reading_type_0 import DeviceLastReadingType0


T = TypeVar("T", bound="Device")


@_attrs_define
class Device:
    id: str
    object_: Literal["device"]
    kind: DeviceKind
    vendor: str
    serial: str
    reporting_interval_seconds: int
    silent_after_minutes: int
    calibration: DeviceCalibration
    simulated: bool
    status: DeviceStatus
    silent: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    model: None | str | Unset = UNSET
    label: None | str | Unset = UNSET
    signing_required: bool | Unset = UNSET
    """ Set by the first signing key (0310): readings only from the device's signed stream. Never cleared. """
    last_reading: DeviceLastReadingType0 | None | Unset = UNSET
    assignment: DeviceAssignmentType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.device_assignment_type_0 import (
            DeviceAssignmentType0,
        )
        from ..models.device_last_reading_type_0 import (
            DeviceLastReadingType0,
        )

        id = self.id

        object_ = self.object_

        kind: str = self.kind

        vendor = self.vendor

        serial = self.serial

        reporting_interval_seconds = self.reporting_interval_seconds

        silent_after_minutes = self.silent_after_minutes

        calibration = self.calibration.to_dict()

        simulated = self.simulated

        status: str = self.status

        silent = self.silent

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        signing_required = self.signing_required

        last_reading: dict[str, Any] | None | Unset
        if isinstance(self.last_reading, Unset):
            last_reading = UNSET
        elif isinstance(self.last_reading, DeviceLastReadingType0):
            last_reading = self.last_reading.to_dict()
        else:
            last_reading = self.last_reading

        assignment: dict[str, Any] | None | Unset
        if isinstance(self.assignment, Unset):
            assignment = UNSET
        elif isinstance(self.assignment, DeviceAssignmentType0):
            assignment = self.assignment.to_dict()
        else:
            assignment = self.assignment

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "kind": kind,
                "vendor": vendor,
                "serial": serial,
                "reporting_interval_seconds": reporting_interval_seconds,
                "silent_after_minutes": silent_after_minutes,
                "calibration": calibration,
                "simulated": simulated,
                "status": status,
                "silent": silent,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if model is not UNSET:
            field_dict["model"] = model
        if label is not UNSET:
            field_dict["label"] = label
        if signing_required is not UNSET:
            field_dict["signing_required"] = signing_required
        if last_reading is not UNSET:
            field_dict["last_reading"] = last_reading
        if assignment is not UNSET:
            field_dict["assignment"] = assignment

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.device_assignment_type_0 import (
            DeviceAssignmentType0,
        )
        from ..models.device_calibration import DeviceCalibration
        from ..models.device_last_reading_type_0 import (
            DeviceLastReadingType0,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["device"], d.pop("object"))
        if object_ != "device":
            raise ValueError(f"object must match const 'device', got '{object_}'")

        kind = check_device_kind(d.pop("kind"))

        vendor = d.pop("vendor")

        serial = d.pop("serial")

        reporting_interval_seconds = d.pop("reporting_interval_seconds")

        silent_after_minutes = d.pop("silent_after_minutes")

        calibration = DeviceCalibration.from_dict(d.pop("calibration"))

        simulated = d.pop("simulated")

        status = check_device_status(d.pop("status"))

        silent = d.pop("silent")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))

        signing_required = d.pop("signing_required", UNSET)

        def _parse_last_reading(data: object) -> DeviceLastReadingType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_reading_type_0 = DeviceLastReadingType0.from_dict(data)

                return last_reading_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceLastReadingType0 | None | Unset, data)

        last_reading = _parse_last_reading(d.pop("last_reading", UNSET))

        def _parse_assignment(data: object) -> DeviceAssignmentType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                assignment_type_0 = DeviceAssignmentType0.from_dict(data)

                return assignment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeviceAssignmentType0 | None | Unset, data)

        assignment = _parse_assignment(d.pop("assignment", UNSET))

        device = cls(
            id=id,
            object_=object_,
            kind=kind,
            vendor=vendor,
            serial=serial,
            reporting_interval_seconds=reporting_interval_seconds,
            silent_after_minutes=silent_after_minutes,
            calibration=calibration,
            simulated=simulated,
            status=status,
            silent=silent,
            created_at=created_at,
            updated_at=updated_at,
            model=model,
            label=label,
            signing_required=signing_required,
            last_reading=last_reading,
            assignment=assignment,
        )

        device.additional_properties = d
        return device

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
