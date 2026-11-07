# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.payment_review_reason import (
    PaymentReviewReason,
    check_payment_review_reason,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PaymentReview")


@_attrs_define
class PaymentReview:
    """Why a payment is in pending_review, and its bounded inquiry (ADR-RAIL-01 section 3a). It is never paid while here."""

    reason: PaymentReviewReason
    """ late_after_attempt_terminal - a confirmation for a provider attempt the provider had already confirmed
    final, or that a newer attempt superseded (DS-174 E-3): a person decides, it is never paid by itself;
    duplicate_payment - money confirmed for an invoice another payment already paid (G1-TM-11.2);
    late_after_resolution - evidence arrived after a reviewed resolution (a new review, never an overturn, TM-11.1);
    late_after_failure - success after a definitive failure (rule R3). """
    since: datetime.datetime
    inquiry_attempts: int | Unset = UNSET
    next_inquiry_at: datetime.datetime | None | Unset = UNSET
    inquiry_deadline: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason: str = self.reason

        since = self.since.isoformat()

        inquiry_attempts = self.inquiry_attempts

        next_inquiry_at: None | str | Unset
        if isinstance(self.next_inquiry_at, Unset):
            next_inquiry_at = UNSET
        elif isinstance(self.next_inquiry_at, datetime.datetime):
            next_inquiry_at = self.next_inquiry_at.isoformat()
        else:
            next_inquiry_at = self.next_inquiry_at

        inquiry_deadline: None | str | Unset
        if isinstance(self.inquiry_deadline, Unset):
            inquiry_deadline = UNSET
        elif isinstance(self.inquiry_deadline, datetime.datetime):
            inquiry_deadline = self.inquiry_deadline.isoformat()
        else:
            inquiry_deadline = self.inquiry_deadline

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
                "since": since,
            }
        )
        if inquiry_attempts is not UNSET:
            field_dict["inquiry_attempts"] = inquiry_attempts
        if next_inquiry_at is not UNSET:
            field_dict["next_inquiry_at"] = next_inquiry_at
        if inquiry_deadline is not UNSET:
            field_dict["inquiry_deadline"] = inquiry_deadline

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reason = check_payment_review_reason(d.pop("reason"))

        since = datetime.datetime.fromisoformat(d.pop("since"))

        inquiry_attempts = d.pop("inquiry_attempts", UNSET)

        def _parse_next_inquiry_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_inquiry_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_inquiry_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        next_inquiry_at = _parse_next_inquiry_at(d.pop("next_inquiry_at", UNSET))

        def _parse_inquiry_deadline(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                inquiry_deadline_type_0 = datetime.datetime.fromisoformat(data)

                return inquiry_deadline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        inquiry_deadline = _parse_inquiry_deadline(d.pop("inquiry_deadline", UNSET))

        payment_review = cls(
            reason=reason,
            since=since,
            inquiry_attempts=inquiry_attempts,
            next_inquiry_at=next_inquiry_at,
            inquiry_deadline=inquiry_deadline,
        )

        payment_review.additional_properties = d
        return payment_review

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
