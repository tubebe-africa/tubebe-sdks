# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_payment_means_channel import (
    InvoicePaymentMeansChannel,
    check_invoice_payment_means_channel,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.payee_account import PayeeAccount


T = TypeVar("T", bound="InvoicePaymentMeans")


@_attrs_define
class InvoicePaymentMeans:
    """How to pay (G7; UBL PaymentMeans BT-81–84; eTIMS pmtTyCd; ISO 20022 CdtrAcct). Quote remittance_reference as the
    payment reference.

    """

    channel: InvoicePaymentMeansChannel
    code: str
    """ UN/CEFACT 4461 payment means code (10 cash, 20 cheque, 30 credit transfer, 48 card, 49 direct debit, 68
    online payment service, ZZZ other). """
    etims_payment_type: str
    """ eTIMS pmtTyCd (01 cash, 02 credit, 04 bank cheque, 05 card, 06 mobile money, 07 other). """
    account: PayeeAccount | Unset = UNSET
    """ The seller's account to pay into (ISO 20022 CdtrAcct). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel: str = self.channel

        code = self.code

        etims_payment_type = self.etims_payment_type

        account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account, Unset):
            account = self.account.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
                "code": code,
                "etims_payment_type": etims_payment_type,
            }
        )
        if account is not UNSET:
            field_dict["account"] = account

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.payee_account import PayeeAccount

        d = dict(src_dict)
        channel = check_invoice_payment_means_channel(d.pop("channel"))

        code = d.pop("code")

        etims_payment_type = d.pop("etims_payment_type")

        _account = d.pop("account", UNSET)
        account: PayeeAccount | Unset
        if isinstance(_account, Unset):
            account = UNSET
        else:
            account = PayeeAccount.from_dict(_account)

        invoice_payment_means = cls(
            channel=channel,
            code=code,
            etims_payment_type=etims_payment_type,
            account=account,
        )

        invoice_payment_means.additional_properties = d
        return invoice_payment_means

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
