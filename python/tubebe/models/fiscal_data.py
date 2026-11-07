# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="FiscalData")


@_attrs_define
class FiscalData:
    """KRA's fiscal data for printing (TIS for OSCU/VSCU v2.0 section 6.23), exactly as returned through the integrator of
    record. On a document of route_mode `simulated` it is synthetic (it starts with SIM) and is not a KRA receipt.
    The QR format is TODO(KRA-VERIFY).

    """

    control_unit_id: None | str
    """ CU ID (OSCU sdcId). """
    control_unit_invoice_number: None | str
    """ CU ID and receipt number separated by "/" (TIS 6.23.4). """
    receipt_number: int
    """ Receipt counter per receipt type (OSCU curRcptNo). """
    total_receipt_number: int | None
    """ Counter of all receipts (OSCU totRcptNo). """
    internal_data: str
    receipt_signature: str
    control_unit_time: datetime.datetime
    """ Time stamped by the control unit (UTC). """
    verification_url: None | str
    """ Where KRA or the integrator shows the receipt, when given. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        control_unit_id: None | str
        control_unit_id = self.control_unit_id

        control_unit_invoice_number: None | str
        control_unit_invoice_number = self.control_unit_invoice_number

        receipt_number = self.receipt_number

        total_receipt_number: int | None
        total_receipt_number = self.total_receipt_number

        internal_data = self.internal_data

        receipt_signature = self.receipt_signature

        control_unit_time = self.control_unit_time.isoformat()

        verification_url: None | str
        verification_url = self.verification_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "control_unit_id": control_unit_id,
                "control_unit_invoice_number": control_unit_invoice_number,
                "receipt_number": receipt_number,
                "total_receipt_number": total_receipt_number,
                "internal_data": internal_data,
                "receipt_signature": receipt_signature,
                "control_unit_time": control_unit_time,
                "verification_url": verification_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_control_unit_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        control_unit_id = _parse_control_unit_id(d.pop("control_unit_id"))

        def _parse_control_unit_invoice_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        control_unit_invoice_number = _parse_control_unit_invoice_number(
            d.pop("control_unit_invoice_number")
        )

        receipt_number = d.pop("receipt_number")

        def _parse_total_receipt_number(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        total_receipt_number = _parse_total_receipt_number(
            d.pop("total_receipt_number")
        )

        internal_data = d.pop("internal_data")

        receipt_signature = d.pop("receipt_signature")

        control_unit_time = datetime.datetime.fromisoformat(d.pop("control_unit_time"))

        def _parse_verification_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        verification_url = _parse_verification_url(d.pop("verification_url"))

        fiscal_data = cls(
            control_unit_id=control_unit_id,
            control_unit_invoice_number=control_unit_invoice_number,
            receipt_number=receipt_number,
            total_receipt_number=total_receipt_number,
            internal_data=internal_data,
            receipt_signature=receipt_signature,
            control_unit_time=control_unit_time,
            verification_url=verification_url,
        )

        fiscal_data.additional_properties = d
        return fiscal_data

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
