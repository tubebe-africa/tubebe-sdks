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

from ..models.cold_chain_alert_direction_type_1 import (
    ColdChainAlertDirectionType1,
    check_cold_chain_alert_direction_type_1,
)
from ..models.cold_chain_alert_direction_type_2_type_1 import (
    ColdChainAlertDirectionType2Type1,
    check_cold_chain_alert_direction_type_2_type_1,
)
from ..models.cold_chain_alert_direction_type_3_type_1 import (
    ColdChainAlertDirectionType3Type1,
    check_cold_chain_alert_direction_type_3_type_1,
)
from ..models.cold_chain_alert_kind import (
    ColdChainAlertKind,
    check_cold_chain_alert_kind,
)
from ..models.cold_chain_alert_status import (
    ColdChainAlertStatus,
    check_cold_chain_alert_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custodian import Custodian


T = TypeVar("T", bound="ColdChainAlert")


@_attrs_define
class ColdChainAlert:
    """A temperature excursion (a run of readings outside the range), a cumulative breach (a consignment's minutes outside
    exceed its profile's limit) or a silent device. custodian_of_record is who held the goods at the start; it names
    custody, never fault.

    """

    id: str
    object_: Literal["cold_chain_alert"]
    kind: ColdChainAlertKind
    status: ColdChainAlertStatus
    started_at: datetime.datetime
    readings_out: int
    minutes: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    device_id: None | str | Unset = UNSET
    consignment_id: None | str | Unset = UNSET
    lot_id: None | str | Unset = UNSET
    shipment_id: None | str | Unset = UNSET
    profile_id: None | str | Unset = UNSET
    direction: (
        ColdChainAlertDirectionType1
        | ColdChainAlertDirectionType2Type1
        | ColdChainAlertDirectionType3Type1
        | None
        | Unset
    ) = UNSET
    ended_at: datetime.datetime | None | Unset = UNSET
    last_out_at: datetime.datetime | None | Unset = UNSET
    peak_celsius: None | str | Unset = UNSET
    custodian_of_record: Custodian | None | Unset = UNSET
    acknowledged_at: datetime.datetime | None | Unset = UNSET
    acknowledgement_note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.custodian import Custodian

        id = self.id

        object_ = self.object_

        kind: str = self.kind

        status: str = self.status

        started_at = self.started_at.isoformat()

        readings_out = self.readings_out

        minutes = self.minutes

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        device_id: None | str | Unset
        if isinstance(self.device_id, Unset):
            device_id = UNSET
        else:
            device_id = self.device_id

        consignment_id: None | str | Unset
        if isinstance(self.consignment_id, Unset):
            consignment_id = UNSET
        else:
            consignment_id = self.consignment_id

        lot_id: None | str | Unset
        if isinstance(self.lot_id, Unset):
            lot_id = UNSET
        else:
            lot_id = self.lot_id

        shipment_id: None | str | Unset
        if isinstance(self.shipment_id, Unset):
            shipment_id = UNSET
        else:
            shipment_id = self.shipment_id

        profile_id: None | str | Unset
        if isinstance(self.profile_id, Unset):
            profile_id = UNSET
        else:
            profile_id = self.profile_id

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        elif (
            isinstance(self.direction, str)
            or isinstance(self.direction, str)
            or isinstance(self.direction, str)
        ):
            direction = self.direction
        else:
            direction = self.direction

        ended_at: None | str | Unset
        if isinstance(self.ended_at, Unset):
            ended_at = UNSET
        elif isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        last_out_at: None | str | Unset
        if isinstance(self.last_out_at, Unset):
            last_out_at = UNSET
        elif isinstance(self.last_out_at, datetime.datetime):
            last_out_at = self.last_out_at.isoformat()
        else:
            last_out_at = self.last_out_at

        peak_celsius: None | str | Unset
        if isinstance(self.peak_celsius, Unset):
            peak_celsius = UNSET
        else:
            peak_celsius = self.peak_celsius

        custodian_of_record: dict[str, Any] | None | Unset
        if isinstance(self.custodian_of_record, Unset):
            custodian_of_record = UNSET
        elif isinstance(self.custodian_of_record, Custodian):
            custodian_of_record = self.custodian_of_record.to_dict()
        else:
            custodian_of_record = self.custodian_of_record

        acknowledged_at: None | str | Unset
        if isinstance(self.acknowledged_at, Unset):
            acknowledged_at = UNSET
        elif isinstance(self.acknowledged_at, datetime.datetime):
            acknowledged_at = self.acknowledged_at.isoformat()
        else:
            acknowledged_at = self.acknowledged_at

        acknowledgement_note: None | str | Unset
        if isinstance(self.acknowledgement_note, Unset):
            acknowledgement_note = UNSET
        else:
            acknowledgement_note = self.acknowledgement_note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "kind": kind,
                "status": status,
                "started_at": started_at,
                "readings_out": readings_out,
                "minutes": minutes,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if consignment_id is not UNSET:
            field_dict["consignment_id"] = consignment_id
        if lot_id is not UNSET:
            field_dict["lot_id"] = lot_id
        if shipment_id is not UNSET:
            field_dict["shipment_id"] = shipment_id
        if profile_id is not UNSET:
            field_dict["profile_id"] = profile_id
        if direction is not UNSET:
            field_dict["direction"] = direction
        if ended_at is not UNSET:
            field_dict["ended_at"] = ended_at
        if last_out_at is not UNSET:
            field_dict["last_out_at"] = last_out_at
        if peak_celsius is not UNSET:
            field_dict["peak_celsius"] = peak_celsius
        if custodian_of_record is not UNSET:
            field_dict["custodian_of_record"] = custodian_of_record
        if acknowledged_at is not UNSET:
            field_dict["acknowledged_at"] = acknowledged_at
        if acknowledgement_note is not UNSET:
            field_dict["acknowledgement_note"] = acknowledgement_note

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custodian import Custodian

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["cold_chain_alert"], d.pop("object"))
        if object_ != "cold_chain_alert":
            raise ValueError(
                f"object must match const 'cold_chain_alert', got '{object_}'"
            )

        kind = check_cold_chain_alert_kind(d.pop("kind"))

        status = check_cold_chain_alert_status(d.pop("status"))

        started_at = datetime.datetime.fromisoformat(d.pop("started_at"))

        readings_out = d.pop("readings_out")

        minutes = d.pop("minutes")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_device_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_id = _parse_device_id(d.pop("device_id", UNSET))

        def _parse_consignment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        consignment_id = _parse_consignment_id(d.pop("consignment_id", UNSET))

        def _parse_lot_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_id = _parse_lot_id(d.pop("lot_id", UNSET))

        def _parse_shipment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shipment_id = _parse_shipment_id(d.pop("shipment_id", UNSET))

        def _parse_profile_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profile_id = _parse_profile_id(d.pop("profile_id", UNSET))

        def _parse_direction(
            data: object,
        ) -> (
            ColdChainAlertDirectionType1
            | ColdChainAlertDirectionType2Type1
            | ColdChainAlertDirectionType3Type1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_1 = check_cold_chain_alert_direction_type_1(data)

                return direction_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_2_type_1 = (
                    check_cold_chain_alert_direction_type_2_type_1(data)
                )

                return direction_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_3_type_1 = (
                    check_cold_chain_alert_direction_type_3_type_1(data)
                )

                return direction_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ColdChainAlertDirectionType1
                | ColdChainAlertDirectionType2Type1
                | ColdChainAlertDirectionType3Type1
                | None
                | Unset,
                data,
            )

        direction = _parse_direction(d.pop("direction", UNSET))

        def _parse_ended_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        ended_at = _parse_ended_at(d.pop("ended_at", UNSET))

        def _parse_last_out_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_out_at = _parse_last_out_at(d.pop("last_out_at", UNSET))

        def _parse_peak_celsius(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        peak_celsius = _parse_peak_celsius(d.pop("peak_celsius", UNSET))

        def _parse_custodian_of_record(data: object) -> Custodian | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custodian_of_record_type_0 = Custodian.from_dict(data)

                return custodian_of_record_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Custodian | None | Unset, data)

        custodian_of_record = _parse_custodian_of_record(
            d.pop("custodian_of_record", UNSET)
        )

        def _parse_acknowledged_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        acknowledged_at = _parse_acknowledged_at(d.pop("acknowledged_at", UNSET))

        def _parse_acknowledgement_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acknowledgement_note = _parse_acknowledgement_note(
            d.pop("acknowledgement_note", UNSET)
        )

        cold_chain_alert = cls(
            id=id,
            object_=object_,
            kind=kind,
            status=status,
            started_at=started_at,
            readings_out=readings_out,
            minutes=minutes,
            created_at=created_at,
            updated_at=updated_at,
            device_id=device_id,
            consignment_id=consignment_id,
            lot_id=lot_id,
            shipment_id=shipment_id,
            profile_id=profile_id,
            direction=direction,
            ended_at=ended_at,
            last_out_at=last_out_at,
            peak_celsius=peak_celsius,
            custodian_of_record=custodian_of_record,
            acknowledged_at=acknowledged_at,
            acknowledgement_note=acknowledgement_note,
        )

        cold_chain_alert.additional_properties = d
        return cold_chain_alert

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
