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

from ..models.serial_pool_serial_format import (
    SerialPoolSerialFormat,
    check_serial_pool_serial_format,
)
from ..models.serial_pool_status import SerialPoolStatus, check_serial_pool_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.serial_pool_counts import SerialPoolCounts


T = TypeVar("T", bound="SerialPool")


@_attrs_define
class SerialPool:
    """Serials issued to one production order and packaging line (A&P "Serial pools per production order"). Serials are
    random and inactive until commissioned. counts reconcile the pool: quantity = issued + commissioned + decommissioned
    + voided. Closing the pool voids what is left.

    """

    id: str
    object_: Literal["serial_pool"]
    product_id: str
    gtin: str
    """ The product's GTIN as GTIN-14. """
    quantity: int
    serial_format: SerialPoolSerialFormat
    """ alphanumeric: 12 characters of Crockford base-32; numeric: 16 digits. Both random. external: serials
    imported from the brand's own line system (a signed serial import), not issued by Tubebe. """
    production_order: str
    location_id: str
    """ The packaging site (one of your locations). """
    line: str
    """ The packaging line at the site. """
    status: SerialPoolStatus
    counts: SerialPoolCounts
    created_at: datetime.datetime
    updated_at: datetime.datetime
    close_note: None | str | Unset = UNSET
    closed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        product_id = self.product_id

        gtin = self.gtin

        quantity = self.quantity

        serial_format: str = self.serial_format

        production_order = self.production_order

        location_id = self.location_id

        line = self.line

        status: str = self.status

        counts = self.counts.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        close_note: None | str | Unset
        if isinstance(self.close_note, Unset):
            close_note = UNSET
        else:
            close_note = self.close_note

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "product_id": product_id,
                "gtin": gtin,
                "quantity": quantity,
                "serial_format": serial_format,
                "production_order": production_order,
                "location_id": location_id,
                "line": line,
                "status": status,
                "counts": counts,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if close_note is not UNSET:
            field_dict["close_note"] = close_note
        if closed_at is not UNSET:
            field_dict["closed_at"] = closed_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.serial_pool_counts import SerialPoolCounts

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["serial_pool"], d.pop("object"))
        if object_ != "serial_pool":
            raise ValueError(f"object must match const 'serial_pool', got '{object_}'")

        product_id = d.pop("product_id")

        gtin = d.pop("gtin")

        quantity = d.pop("quantity")

        serial_format = check_serial_pool_serial_format(d.pop("serial_format"))

        production_order = d.pop("production_order")

        location_id = d.pop("location_id")

        line = d.pop("line")

        status = check_serial_pool_status(d.pop("status"))

        counts = SerialPoolCounts.from_dict(d.pop("counts"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_close_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        close_note = _parse_close_note(d.pop("close_note", UNSET))

        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)

                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closed_at", UNSET))

        serial_pool = cls(
            id=id,
            object_=object_,
            product_id=product_id,
            gtin=gtin,
            quantity=quantity,
            serial_format=serial_format,
            production_order=production_order,
            location_id=location_id,
            line=line,
            status=status,
            counts=counts,
            created_at=created_at,
            updated_at=updated_at,
            close_note=close_note,
            closed_at=closed_at,
        )

        serial_pool.additional_properties = d
        return serial_pool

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
