# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_create_payment_means_channel import (
    InvoiceCreatePaymentMeansChannel,
    check_invoice_create_payment_means_channel,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.payee_account import PayeeAccount


T = TypeVar("T", bound="InvoiceCreatePaymentMeans")


@_attrs_define
class InvoiceCreatePaymentMeans:
    """How to pay (G7). credit_transfer needs a bank_account or iban; mobile_money an mpesa_paybill or mpesa_till."""

    channel: InvoiceCreatePaymentMeansChannel
    account: PayeeAccount | Unset = UNSET
    """ The seller's account to pay into (ISO 20022 CdtrAcct). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel: str = self.channel

        account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.account, Unset):
            account = self.account.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel": channel,
            }
        )
        if account is not UNSET:
            field_dict["account"] = account

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.payee_account import PayeeAccount

        d = dict(src_dict)
        channel = check_invoice_create_payment_means_channel(d.pop("channel"))

        _account = d.pop("account", UNSET)
        account: PayeeAccount | Unset
        if isinstance(_account, Unset):
            account = UNSET
        else:
            account = PayeeAccount.from_dict(_account)

        invoice_create_payment_means = cls(
            channel=channel,
            account=account,
        )

        invoice_create_payment_means.additional_properties = d
        return invoice_create_payment_means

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
