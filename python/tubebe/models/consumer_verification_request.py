# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.consumer_verification_request_channel import (
    ConsumerVerificationRequestChannel,
    check_consumer_verification_request_channel,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ConsumerVerificationRequest")


@_attrs_define
class ConsumerVerificationRequest:
    code: str
    """ The scanned QR: a GS1 Digital Link or an element string with a serial. """
    channel: ConsumerVerificationRequestChannel | Unset = UNSET
    """ qr (scanned, the default) or web (typed on the page). """
    secure_code: str | Unset = UNSET
    """ Optional: the hidden code from under the scratch panel or inside the pack (XXXXX-XXXXX; spaces, hyphens and
    look-alike letters are ignored). Revealing it records it as used. At most 5 a minute and 5 wrong codes a day
    from one network (429). """
    reveal_receipt: str | Unset = UNSET
    """ Optional: the receipt this device was given at its own first reveal of this code, so a later check answers
    used_by_you instead of already_used. """

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel

        secure_code = self.secure_code

        reveal_receipt = self.reveal_receipt

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
            }
        )
        if channel is not UNSET:
            field_dict["channel"] = channel
        if secure_code is not UNSET:
            field_dict["secure_code"] = secure_code
        if reveal_receipt is not UNSET:
            field_dict["reveal_receipt"] = reveal_receipt

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        code = d.pop("code")

        _channel = d.pop("channel", UNSET)
        channel: ConsumerVerificationRequestChannel | Unset
        if isinstance(_channel, Unset):
            channel = UNSET
        else:
            channel = check_consumer_verification_request_channel(_channel)

        secure_code = d.pop("secure_code", UNSET)

        reveal_receipt = d.pop("reveal_receipt", UNSET)

        consumer_verification_request = cls(
            code=code,
            channel=channel,
            secure_code=secure_code,
            reveal_receipt=reveal_receipt,
        )

        return consumer_verification_request
