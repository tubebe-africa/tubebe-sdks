# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.approval_action import ApprovalAction, check_approval_action
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_create_payload import ApprovalCreatePayload
    from ..models.metadata import Metadata


T = TypeVar("T", bound="ApprovalCreate")


@_attrs_define
class ApprovalCreate:
    action: ApprovalAction
    """ A gateable action: invoice.issue (POST /invoices/{id}/issue), trading_terms.create (POST /trading-terms),
    trading_terms.update (PATCH /trading-terms/{id}), trading_terms.end (POST /trading-terms/{id}/end),
    webhook_endpoint.create (POST /webhook-endpoints), webhook_endpoint.update (PATCH /webhook-endpoints/{id}),
    webhook_endpoint.delete (DELETE /webhook-endpoints/{id}), approval_policy.update (PATCH /approval-policy, when
    it loosens the policy), payment.create (POST /payments), payment_instruction.create (POST
    /payments/{id}/instructions), payment.cash_declare (POST /payments/{id}/cash-declarations),
    payment.confirm_receipt (POST /payments/{id}/confirm-receipt), payment_destination.create (POST /payment-
    destinations), payment_destination.change (POST /payment-destinations/{id}/versions). payment.create,
    payment_instruction.create, payment.cash_declare and payment_destination.change always need one (Tubebe Rail,
    R2-B.1, ADR-RAIL-07). New actions may be added. """
    target_id: str | Unset = UNSET
    """ Required for actions on an existing object (invoice.issue, trading_terms.update and end,
    webhook_endpoint.update and delete); omitted for create actions and approval_policy.update. """
    payload: ApprovalCreatePayload | Unset = UNSET
    """ The body the operation will receive. Required for create and change actions; optional for trading_terms.end;
    not allowed for invoice.issue and webhook_endpoint.delete. Its fields keep the classes of the operation's own
    body (identifiers.mpesa_phone of a payment destination is C3); the approval stores and shows those masked
    (Approval.payload, DS-207). """
    reason: str | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """

    def to_dict(self) -> dict[str, Any]:
        action: str = self.action

        target_id = self.target_id

        payload: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payload, Unset):
            payload = self.payload.to_dict()

        reason = self.reason

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
            }
        )
        if target_id is not UNSET:
            field_dict["target_id"] = target_id
        if payload is not UNSET:
            field_dict["payload"] = payload
        if reason is not UNSET:
            field_dict["reason"] = reason
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_create_payload import (
            ApprovalCreatePayload,
        )
        from ..models.metadata import Metadata

        d = dict(src_dict)
        action = check_approval_action(d.pop("action"))

        target_id = d.pop("target_id", UNSET)

        _payload = d.pop("payload", UNSET)
        payload: ApprovalCreatePayload | Unset
        if isinstance(_payload, Unset):
            payload = UNSET
        else:
            payload = ApprovalCreatePayload.from_dict(_payload)

        reason = d.pop("reason", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

        approval_create = cls(
            action=action,
            target_id=target_id,
            payload=payload,
            reason=reason,
            metadata=metadata,
        )

        return approval_create
