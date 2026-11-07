# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.payment_mode import PaymentMode, check_payment_mode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metadata import Metadata
    from ..models.money import Money


T = TypeVar("T", bound="PaymentCreate")


@_attrs_define
class PaymentCreate:
    """Exactly one of invoice_id or trade_id (422 otherwise); amount is required with trade_id and defaults to the
    invoice's amount due, never more (422 intent_amount_mismatch).

    """

    invoice_id: str | Unset = UNSET
    """ An issued or validated invoice you are the seller or the buyer of. """
    trade_id: str | Unset = UNSET
    """ A trade you are a party to (no invoice). """
    amount: Money | Unset = UNSET
    """ A monetary amount. `amount` is a decimal string, never a float. """
    preferred_mode: PaymentMode | Unset = UNSET
    """ ADR-RAIL-01 section 2. Chosen by the server from the flags of the payer, the payee and the environment; a
    preferred_mode is a hint only. Each mode has its own feature flag, off in production. tubebe_revenue (DS-173): a
    prepaid top-up paid into Tubebe's own revenue account (never the client-collection account); never chosen for a
    trade payment. """
    cash_on_delivery: bool | Unset = UNSET
    """ Cash on delivery (cod_enabled; merchant-direct). Default false. """
    instalments_allowed: bool | Unset = UNSET
    due_at: datetime.datetime | Unset = UNSET
    """ An instruction lapses at this time when nothing was received (never while a provider outcome is unknown).
    """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice_id = self.invoice_id

        trade_id = self.trade_id

        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        preferred_mode: str | Unset = UNSET
        if not isinstance(self.preferred_mode, Unset):
            preferred_mode = self.preferred_mode

        cash_on_delivery = self.cash_on_delivery

        instalments_allowed = self.instalments_allowed

        due_at: str | Unset = UNSET
        if not isinstance(self.due_at, Unset):
            due_at = self.due_at.isoformat()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice_id is not UNSET:
            field_dict["invoice_id"] = invoice_id
        if trade_id is not UNSET:
            field_dict["trade_id"] = trade_id
        if amount is not UNSET:
            field_dict["amount"] = amount
        if preferred_mode is not UNSET:
            field_dict["preferred_mode"] = preferred_mode
        if cash_on_delivery is not UNSET:
            field_dict["cash_on_delivery"] = cash_on_delivery
        if instalments_allowed is not UNSET:
            field_dict["instalments_allowed"] = instalments_allowed
        if due_at is not UNSET:
            field_dict["due_at"] = due_at
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.metadata import Metadata
        from ..models.money import Money

        d = dict(src_dict)
        invoice_id = d.pop("invoice_id", UNSET)

        trade_id = d.pop("trade_id", UNSET)

        _amount = d.pop("amount", UNSET)
        amount: Money | Unset
        if isinstance(_amount, Unset):
            amount = UNSET
        else:
            amount = Money.from_dict(_amount)

        _preferred_mode = d.pop("preferred_mode", UNSET)
        preferred_mode: PaymentMode | Unset
        if isinstance(_preferred_mode, Unset):
            preferred_mode = UNSET
        else:
            preferred_mode = check_payment_mode(_preferred_mode)

        cash_on_delivery = d.pop("cash_on_delivery", UNSET)

        instalments_allowed = d.pop("instalments_allowed", UNSET)

        _due_at = d.pop("due_at", UNSET)
        due_at: datetime.datetime | Unset
        if isinstance(_due_at, Unset):
            due_at = UNSET
        else:
            due_at = datetime.datetime.fromisoformat(_due_at)

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

        payment_create = cls(
            invoice_id=invoice_id,
            trade_id=trade_id,
            amount=amount,
            preferred_mode=preferred_mode,
            cash_on_delivery=cash_on_delivery,
            instalments_allowed=instalments_allowed,
            due_at=due_at,
            metadata=metadata,
        )

        payment_create.additional_properties = d
        return payment_create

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
