# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.payment_initiation_channel import (
    PaymentInitiationChannel,
    check_payment_initiation_channel,
)
from ..models.payment_initiation_provider import (
    PaymentInitiationProvider,
    check_payment_initiation_provider,
)
from ..models.payment_initiation_status import (
    PaymentInitiationStatus,
    check_payment_initiation_status,
)

if TYPE_CHECKING:
    from ..models.payment_initiation_terminal_type_1 import (
        PaymentInitiationTerminalType1,
    )


T = TypeVar("T", bound="PaymentInitiation")


@_attrs_define
class PaymentInitiation:
    """The asynchronous initiation of an M-Pesa prompt or a card checkout (DS-173; ADR-RAIL-09), separate from the
    payment's status: it says whether the request reached the provider, never whether money moved. queued - committed,
    nothing sent yet; sending - the worker holds it; sent - the provider accepted it (not evidence of payment); failed -
    nothing reached the payer; unknown - it may have been sent and no answer came (it is never sent again; the
    provider's callback, Tubebe's re-query or a review resolves the payment); cancelled - withdrawn before it was sent.
    A payment may carry more than one provider attempt (DS-174 E-1): never automatically and never two open at once;
    initiation shows the latest. A new attempt is possible only when the provider's own answer (Tubebe's status inquiry:
    STK Query or Paystack Verify, or the provider refusing the request) confirmed the previous one final and unpaid
    (terminal; local expiry or an unknown outcome never does), or, for a Paystack card checkout only, once its checkout
    has expired (3 days after it was sent) and Tubebe's final Verify found no payment (DS-212), and only on the payer's
    fresh instruction (POST /payments/{payment_id}/instructions with a new Idempotency-Key).

    """

    instruction_id: str
    attempt_no: int
    """ The provider attempt's number on its payment (1, then 2.. for each new attempt; at most 9: the STK account
    reference of attempt n > 1 is the collection reference plus n). """
    terminal: None | PaymentInitiationTerminalType1
    """ That this attempt is final and unpaid: the provider's own confirmation (DS-174 E-1), Tubebe's request
    journal proving it was never sent to the provider (DS-181 (1)), or, for a Paystack card checkout only, its
    checkout's expiry followed by Tubebe's final Verify finding no payment (DS-212 (2)); null while it is not. An
    attempt whose sending started and got no answer is never final here, except a card checkout once it has expired.
    """
    new_attempt_allowed: bool
    """ Whether the payer may start a new attempt now (the latest attempt is final by the provider's answer, proven
    never sent, or ended by its card checkout's expiry, nothing was received, the payment is open). """
    channel: PaymentInitiationChannel
    provider: PaymentInitiationProvider
    status: PaymentInitiationStatus
    attempts: int
    """ Times the worker took it up (a retry happens only when nothing was recorded, so nothing was sent). """
    provider_reference: None | str
    """ The STK CheckoutRequestID once sent, or the Paystack reference (fixed before the call). """
    error_code: None | str
    """ Why it failed, waits or is unknown: a code, never a message. """
    checkout_url: None | str
    """ card_checkout: the Paystack hosted checkout, to the payer only and only while the payment awaits payment and
    the checkout has not expired (opening it shows the payer's e-mail; it never carries the e-mail itself). Null in
    events, for the supplier, once purged, and once the checkout has expired: 3 days after sent_at (Paystack's
    authorization_url lifetime, written 2026-10-22; DS-212 (3)), even before the attempt shows terminal. Present and
    null, never omitted. """
    sent_at: datetime.datetime | None
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.payment_initiation_terminal_type_1 import (
            PaymentInitiationTerminalType1,
        )

        instruction_id = self.instruction_id

        attempt_no = self.attempt_no

        terminal: dict[str, Any] | None
        if isinstance(self.terminal, PaymentInitiationTerminalType1):
            terminal = self.terminal.to_dict()
        else:
            terminal = self.terminal

        new_attempt_allowed = self.new_attempt_allowed

        channel: str = self.channel

        provider: str = self.provider

        status: str = self.status

        attempts = self.attempts

        provider_reference: None | str
        provider_reference = self.provider_reference

        error_code: None | str
        error_code = self.error_code

        checkout_url: None | str
        checkout_url = self.checkout_url

        sent_at: None | str
        if isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "instruction_id": instruction_id,
                "attempt_no": attempt_no,
                "terminal": terminal,
                "new_attempt_allowed": new_attempt_allowed,
                "channel": channel,
                "provider": provider,
                "status": status,
                "attempts": attempts,
                "provider_reference": provider_reference,
                "error_code": error_code,
                "checkout_url": checkout_url,
                "sent_at": sent_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.payment_initiation_terminal_type_1 import (
            PaymentInitiationTerminalType1,
        )

        d = dict(src_dict)
        instruction_id = d.pop("instruction_id")

        attempt_no = d.pop("attempt_no")

        def _parse_terminal(data: object) -> None | PaymentInitiationTerminalType1:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                terminal_type_1 = PaymentInitiationTerminalType1.from_dict(data)

                return terminal_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PaymentInitiationTerminalType1, data)

        terminal = _parse_terminal(d.pop("terminal"))

        new_attempt_allowed = d.pop("new_attempt_allowed")

        channel = check_payment_initiation_channel(d.pop("channel"))

        provider = check_payment_initiation_provider(d.pop("provider"))

        status = check_payment_initiation_status(d.pop("status"))

        attempts = d.pop("attempts")

        def _parse_provider_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider_reference = _parse_provider_reference(d.pop("provider_reference"))

        def _parse_error_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_code = _parse_error_code(d.pop("error_code"))

        def _parse_checkout_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        checkout_url = _parse_checkout_url(d.pop("checkout_url"))

        def _parse_sent_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)

                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        sent_at = _parse_sent_at(d.pop("sent_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        payment_initiation = cls(
            instruction_id=instruction_id,
            attempt_no=attempt_no,
            terminal=terminal,
            new_attempt_allowed=new_attempt_allowed,
            channel=channel,
            provider=provider,
            status=status,
            attempts=attempts,
            provider_reference=provider_reference,
            error_code=error_code,
            checkout_url=checkout_url,
            sent_at=sent_at,
            updated_at=updated_at,
        )

        payment_initiation.additional_properties = d
        return payment_initiation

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
