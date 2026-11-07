# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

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

from ..models.fee_invoice_payment_channel import (
    FeeInvoicePaymentChannel,
    check_fee_invoice_payment_channel,
)

if TYPE_CHECKING:
    from ..models.money import Money


T = TypeVar("T", bound="FeeInvoicePayment")


@_attrs_define
class FeeInvoicePayment:
    object_: Literal["fee_invoice_payment"]
    payment_id: str
    """ The payment to Tubebe: follow it (and read the card checkout URL once it is sent) at GET
    /payments/{payment_id}. """
    instruction_id: str
    invoice_id: str
    amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    channel: FeeInvoicePaymentChannel
    status: str
    """ The payment's status (awaiting_payment once queued). """
    initiation: str
    """ The initiation's state: queued (the dispatch worker sends it after the commit). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        payment_id = self.payment_id

        instruction_id = self.instruction_id

        invoice_id = self.invoice_id

        amount = self.amount.to_dict()

        channel: str = self.channel

        status = self.status

        initiation = self.initiation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "payment_id": payment_id,
                "instruction_id": instruction_id,
                "invoice_id": invoice_id,
                "amount": amount,
                "channel": channel,
                "status": status,
                "initiation": initiation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.money import Money

        d = dict(src_dict)
        object_ = cast(Literal["fee_invoice_payment"], d.pop("object"))
        if object_ != "fee_invoice_payment":
            raise ValueError(
                f"object must match const 'fee_invoice_payment', got '{object_}'"
            )

        payment_id = d.pop("payment_id")

        instruction_id = d.pop("instruction_id")

        invoice_id = d.pop("invoice_id")

        amount = Money.from_dict(d.pop("amount"))

        channel = check_fee_invoice_payment_channel(d.pop("channel"))

        status = d.pop("status")

        initiation = d.pop("initiation")

        fee_invoice_payment = cls(
            object_=object_,
            payment_id=payment_id,
            instruction_id=instruction_id,
            invoice_id=invoice_id,
            amount=amount,
            channel=channel,
            status=status,
            initiation=initiation,
        )

        fee_invoice_payment.additional_properties = d
        return fee_invoice_payment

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
