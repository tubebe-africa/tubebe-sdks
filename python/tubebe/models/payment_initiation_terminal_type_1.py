# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.payment_initiation_terminal_type_1_basis import (
    PaymentInitiationTerminalType1Basis,
    check_payment_initiation_terminal_type_1_basis,
)

T = TypeVar("T", bound="PaymentInitiationTerminalType1")


@_attrs_define
class PaymentInitiationTerminalType1:
    at: datetime.datetime
    basis: PaymentInitiationTerminalType1Basis
    """ Whose answer: Tubebe's STK Query, Tubebe's Paystack Verify, the provider refusing the request itself,
    never_sent: Tubebe's request journal holds no request for the attempt, so the provider never received it (DS-181
    (1)), or checkout_expired: a Paystack card checkout whose authorization_url expired (3 days, Paystack in
    writing) and whose final Verify by Tubebe reported no payment (DS-212 (2)); money reported for the attempt
    afterwards goes to review, never paid automatically. Clients must tolerate new values. """
    code: str
    """ The provider's code (for example 1032, failed), for never_sent why it could not be sent (for example
    attempts_exhausted:no_connection), or for checkout_expired what the final Verify answered (for example
    abandoned, transaction_not_found). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at.isoformat()

        basis: str = self.basis

        code = self.code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "at": at,
                "basis": basis,
                "code": code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        at = datetime.datetime.fromisoformat(d.pop("at"))

        basis = check_payment_initiation_terminal_type_1_basis(d.pop("basis"))

        code = d.pop("code")

        payment_initiation_terminal_type_1 = cls(
            at=at,
            basis=basis,
            code=code,
        )

        payment_initiation_terminal_type_1.additional_properties = d
        return payment_initiation_terminal_type_1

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
