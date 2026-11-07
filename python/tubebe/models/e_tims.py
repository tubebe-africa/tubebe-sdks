# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.e_tims_fiscal_state import ETimsFiscalState, check_e_tims_fiscal_state
from ..models.e_tims_status import ETimsStatus, check_e_tims_status
from ..types import UNSET, Unset

T = TypeVar("T", bound="ETims")


@_attrs_define
class ETims:
    """Kenya Revenue Authority eTIMS validation of this invoice: the projection of its e-invoice (GET /e-invoices/{id}).
    status is pending only once something was sent to KRA; fiscal_state is the precise operational state.

    """

    status: ETimsStatus | Unset = UNSET
    """ not_submitted until the e-invoice is sent (and always when fiscal_state is not_configured); pending while
    sent without an answer (submitting, unknown); validated only on KRA's acceptance. """
    fiscal_state: ETimsFiscalState | Unset = UNSET
    """ The e-invoice's state (G1 advisory D8), or not_configured when Tubebe does not submit this invoice (eTIMS
    off for the seller, or no active fiscal registration). Clients must tolerate unknown values. """
    e_invoice_id: str | Unset = UNSET
    """ The e-invoice (fiscal document), when there is one. """
    control_unit_invoice_number: str | Unset = UNSET
    """ CU invoice number assigned by KRA. """
    receipt_signature: str | Unset = UNSET
    qr_url: str | Unset = UNSET
    rejection_code: str | Unset = UNSET
    rejection_message: str | Unset = UNSET
    validated_at: datetime.datetime | Unset = UNSET
    sdc_id: str | Unset = UNSET
    """ Sales data controller ID (eTIMS sdcId) (G24). """
    receipt_number: int | Unset = UNSET
    """ eTIMS rcptNo. """
    total_receipt_number: int | Unset = UNSET
    """ eTIMS totRcptNo. """
    internal_data: str | Unset = UNSET
    """ eTIMS intrlData, printed on the invoice. """
    mrc_number: str | Unset = UNSET
    """ Machine registration code (eTIMS mrcNo). """
    invoice_sequence: int | Unset = UNSET
    """ Numeric per-branch sequence submitted as invcNo. """
    submitted_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        fiscal_state: str | Unset = UNSET
        if not isinstance(self.fiscal_state, Unset):
            fiscal_state = self.fiscal_state

        e_invoice_id = self.e_invoice_id

        control_unit_invoice_number = self.control_unit_invoice_number

        receipt_signature = self.receipt_signature

        qr_url = self.qr_url

        rejection_code = self.rejection_code

        rejection_message = self.rejection_message

        validated_at: str | Unset = UNSET
        if not isinstance(self.validated_at, Unset):
            validated_at = self.validated_at.isoformat()

        sdc_id = self.sdc_id

        receipt_number = self.receipt_number

        total_receipt_number = self.total_receipt_number

        internal_data = self.internal_data

        mrc_number = self.mrc_number

        invoice_sequence = self.invoice_sequence

        submitted_at: str | Unset = UNSET
        if not isinstance(self.submitted_at, Unset):
            submitted_at = self.submitted_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if fiscal_state is not UNSET:
            field_dict["fiscal_state"] = fiscal_state
        if e_invoice_id is not UNSET:
            field_dict["e_invoice_id"] = e_invoice_id
        if control_unit_invoice_number is not UNSET:
            field_dict["control_unit_invoice_number"] = control_unit_invoice_number
        if receipt_signature is not UNSET:
            field_dict["receipt_signature"] = receipt_signature
        if qr_url is not UNSET:
            field_dict["qr_url"] = qr_url
        if rejection_code is not UNSET:
            field_dict["rejection_code"] = rejection_code
        if rejection_message is not UNSET:
            field_dict["rejection_message"] = rejection_message
        if validated_at is not UNSET:
            field_dict["validated_at"] = validated_at
        if sdc_id is not UNSET:
            field_dict["sdc_id"] = sdc_id
        if receipt_number is not UNSET:
            field_dict["receipt_number"] = receipt_number
        if total_receipt_number is not UNSET:
            field_dict["total_receipt_number"] = total_receipt_number
        if internal_data is not UNSET:
            field_dict["internal_data"] = internal_data
        if mrc_number is not UNSET:
            field_dict["mrc_number"] = mrc_number
        if invoice_sequence is not UNSET:
            field_dict["invoice_sequence"] = invoice_sequence
        if submitted_at is not UNSET:
            field_dict["submitted_at"] = submitted_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: ETimsStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_e_tims_status(_status)

        _fiscal_state = d.pop("fiscal_state", UNSET)
        fiscal_state: ETimsFiscalState | Unset
        if isinstance(_fiscal_state, Unset):
            fiscal_state = UNSET
        else:
            fiscal_state = check_e_tims_fiscal_state(_fiscal_state)

        e_invoice_id = d.pop("e_invoice_id", UNSET)

        control_unit_invoice_number = d.pop("control_unit_invoice_number", UNSET)

        receipt_signature = d.pop("receipt_signature", UNSET)

        qr_url = d.pop("qr_url", UNSET)

        rejection_code = d.pop("rejection_code", UNSET)

        rejection_message = d.pop("rejection_message", UNSET)

        _validated_at = d.pop("validated_at", UNSET)
        validated_at: datetime.datetime | Unset
        if isinstance(_validated_at, Unset):
            validated_at = UNSET
        else:
            validated_at = datetime.datetime.fromisoformat(_validated_at)

        sdc_id = d.pop("sdc_id", UNSET)

        receipt_number = d.pop("receipt_number", UNSET)

        total_receipt_number = d.pop("total_receipt_number", UNSET)

        internal_data = d.pop("internal_data", UNSET)

        mrc_number = d.pop("mrc_number", UNSET)

        invoice_sequence = d.pop("invoice_sequence", UNSET)

        _submitted_at = d.pop("submitted_at", UNSET)
        submitted_at: datetime.datetime | Unset
        if isinstance(_submitted_at, Unset):
            submitted_at = UNSET
        else:
            submitted_at = datetime.datetime.fromisoformat(_submitted_at)

        e_tims = cls(
            status=status,
            fiscal_state=fiscal_state,
            e_invoice_id=e_invoice_id,
            control_unit_invoice_number=control_unit_invoice_number,
            receipt_signature=receipt_signature,
            qr_url=qr_url,
            rejection_code=rejection_code,
            rejection_message=rejection_message,
            validated_at=validated_at,
            sdc_id=sdc_id,
            receipt_number=receipt_number,
            total_receipt_number=total_receipt_number,
            internal_data=internal_data,
            mrc_number=mrc_number,
            invoice_sequence=invoice_sequence,
            submitted_at=submitted_at,
        )

        e_tims.additional_properties = d
        return e_tims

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
