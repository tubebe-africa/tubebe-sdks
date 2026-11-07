# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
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

from ..models.action_class import ActionClass, check_action_class
from ..models.approval_action import ApprovalAction, check_approval_action
from ..models.approval_status import ApprovalStatus, check_approval_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_decision import ApprovalDecision
    from ..models.approval_evidence_type_0 import ApprovalEvidenceType0
    from ..models.approval_operation import ApprovalOperation
    from ..models.approval_payload_type_0 import ApprovalPayloadType0
    from ..models.approval_principal import ApprovalPrincipal
    from ..models.approval_target import ApprovalTarget
    from ..models.approval_vote import ApprovalVote
    from ..models.metadata import Metadata
    from ..models.money import Money


T = TypeVar("T", bound="Approval")


@_attrs_define
class Approval:
    """A request for approval of one gateable action (the Approvals inbox). Private to the organisation. Requested by one
    principal, approved by approvals_required distinct other principals holding approvals:decide (never the requester,
    never an AI agent; each principal counts once), then used once: the operation is called with Tubebe-Approval set to
    this ID and, for create and change actions, exactly the body that was approved (payload, with any masked field in
    full). One rejection ends it. Expiry never approves.

    """

    id: str
    object_: Literal["approval"]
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
    action_class: ActionClass
    """ AI Action Class (AI Action Policy §3): a0 search, a1 recommend, a2 draft, a3 legal/financial/egress, a4
    destructive or security. """
    status: ApprovalStatus
    """ pending: waiting for a decision, or for more approvers (approvals_received < approvals_required). approved:
    the quorum is met; may be used once until expires_at. executed: used. rejected, cancelled, expired: nothing ran.
    """
    operation: ApprovalOperation
    """ The call to make once approved, with the header Tubebe-Approval set to the approval's ID. """
    requested_by: ApprovalPrincipal
    """ Who acted: the OAuth client and the token subject. At Entry every caller is an API client of the
    organisation (a machine identity); human users arrive with Tubebe ID roles (Stage 11). """
    requested_at: datetime.datetime
    expires_at: datetime.datetime
    """ Pending: the decision deadline (A3 72 h, A4 4 h). Approved: the deadline to use it (the class timeout from
    the decision). """
    approvals_required: int
    """ How many distinct approvers this request needs: the policy's rule for the action at its amount when
    requested, at least 1. Raised (never lowered) if the policy asks for more before the quorum is met. When the
    gated call is made, the policy must not ask for more than this (409 approval_quorum_insufficient). """
    approvals_received: int
    """ How many distinct approvers have approved so far. """
    approvals: list[ApprovalVote]
    """ Who approved, oldest first. """
    amount: Money | None
    """ The amount the quorum was evaluated on (the action's amount_basis, for example the invoice total), in the
    currency's minor unit (a finer fraction is rounded away from zero, so a threshold is never evaded by it); null
    for an action without one. """
    created_at: datetime.datetime
    updated_at: datetime.datetime
    target: ApprovalTarget | None | Unset = UNSET
    """ Null for an action that creates an object. """
    payload: ApprovalPayloadType0 | None | Unset = UNSET
    """ The request body the operation must receive (null when it takes none), as the approver sees it: C0 to C2
    values only (DS-207). A body field the operation's contract classes secret, C3 or C4 (the M-Pesa phone of a
    payment destination), and, when your organisation is a sole trader, a field raised to C3 for one (a
    destination's display_name and bank account_number), is masked: a phone or number becomes <field>_last3 (its
    last three characters, for example identifiers.mpesa_phone_last3), anything else is left out. The call must
    still carry the full approved values: the approval is bound to the full body by a keyed digest, so any other
    value is refused (409 approval_mismatch). """
    evidence: ApprovalEvidenceType0 | None | Unset = UNSET
    """ The target as it was when the approval was requested, for the approver (AI-4.1). C0 to C2 values only,
    masked as payload is. """
    reason: None | str | Unset = UNSET
    """ Why the requester asks. """
    reminded_at: datetime.datetime | None | Unset = UNSET
    """ A3: the 24-hour reminder (approval.reminded). """
    escalated_at: datetime.datetime | None | Unset = UNSET
    """ A3: the 48-hour escalation to the administrator (approval.escalated). """
    decision: ApprovalDecision | None | Unset = UNSET
    """ The final decision: the approver who completed the quorum, or the rejection. """
    cancelled_at: datetime.datetime | None | Unset = UNSET
    executed_at: datetime.datetime | None | Unset = UNSET
    executed_by: ApprovalPrincipal | None | Unset = UNSET
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.approval_decision import ApprovalDecision
        from ..models.approval_evidence_type_0 import (
            ApprovalEvidenceType0,
        )
        from ..models.approval_payload_type_0 import (
            ApprovalPayloadType0,
        )
        from ..models.approval_principal import ApprovalPrincipal
        from ..models.approval_target import ApprovalTarget
        from ..models.money import Money

        id = self.id

        object_ = self.object_

        action: str = self.action

        action_class: str = self.action_class

        status: str = self.status

        operation = self.operation.to_dict()

        requested_by = self.requested_by.to_dict()

        requested_at = self.requested_at.isoformat()

        expires_at = self.expires_at.isoformat()

        approvals_required = self.approvals_required

        approvals_received = self.approvals_received

        approvals = []
        for approvals_item_data in self.approvals:
            approvals_item = approvals_item_data.to_dict()
            approvals.append(approvals_item)

        amount: dict[str, Any] | None
        if isinstance(self.amount, Money):
            amount = self.amount.to_dict()
        else:
            amount = self.amount

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        target: dict[str, Any] | None | Unset
        if isinstance(self.target, Unset):
            target = UNSET
        elif isinstance(self.target, ApprovalTarget):
            target = self.target.to_dict()
        else:
            target = self.target

        payload: dict[str, Any] | None | Unset
        if isinstance(self.payload, Unset):
            payload = UNSET
        elif isinstance(self.payload, ApprovalPayloadType0):
            payload = self.payload.to_dict()
        else:
            payload = self.payload

        evidence: dict[str, Any] | None | Unset
        if isinstance(self.evidence, Unset):
            evidence = UNSET
        elif isinstance(self.evidence, ApprovalEvidenceType0):
            evidence = self.evidence.to_dict()
        else:
            evidence = self.evidence

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        reminded_at: None | str | Unset
        if isinstance(self.reminded_at, Unset):
            reminded_at = UNSET
        elif isinstance(self.reminded_at, datetime.datetime):
            reminded_at = self.reminded_at.isoformat()
        else:
            reminded_at = self.reminded_at

        escalated_at: None | str | Unset
        if isinstance(self.escalated_at, Unset):
            escalated_at = UNSET
        elif isinstance(self.escalated_at, datetime.datetime):
            escalated_at = self.escalated_at.isoformat()
        else:
            escalated_at = self.escalated_at

        decision: dict[str, Any] | None | Unset
        if isinstance(self.decision, Unset):
            decision = UNSET
        elif isinstance(self.decision, ApprovalDecision):
            decision = self.decision.to_dict()
        else:
            decision = self.decision

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        executed_at: None | str | Unset
        if isinstance(self.executed_at, Unset):
            executed_at = UNSET
        elif isinstance(self.executed_at, datetime.datetime):
            executed_at = self.executed_at.isoformat()
        else:
            executed_at = self.executed_at

        executed_by: dict[str, Any] | None | Unset
        if isinstance(self.executed_by, Unset):
            executed_by = UNSET
        elif isinstance(self.executed_by, ApprovalPrincipal):
            executed_by = self.executed_by.to_dict()
        else:
            executed_by = self.executed_by

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "action": action,
                "action_class": action_class,
                "status": status,
                "operation": operation,
                "requested_by": requested_by,
                "requested_at": requested_at,
                "expires_at": expires_at,
                "approvals_required": approvals_required,
                "approvals_received": approvals_received,
                "approvals": approvals,
                "amount": amount,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if target is not UNSET:
            field_dict["target"] = target
        if payload is not UNSET:
            field_dict["payload"] = payload
        if evidence is not UNSET:
            field_dict["evidence"] = evidence
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reminded_at is not UNSET:
            field_dict["reminded_at"] = reminded_at
        if escalated_at is not UNSET:
            field_dict["escalated_at"] = escalated_at
        if decision is not UNSET:
            field_dict["decision"] = decision
        if cancelled_at is not UNSET:
            field_dict["cancelled_at"] = cancelled_at
        if executed_at is not UNSET:
            field_dict["executed_at"] = executed_at
        if executed_by is not UNSET:
            field_dict["executed_by"] = executed_by
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_decision import ApprovalDecision
        from ..models.approval_evidence_type_0 import (
            ApprovalEvidenceType0,
        )
        from ..models.approval_operation import ApprovalOperation
        from ..models.approval_payload_type_0 import (
            ApprovalPayloadType0,
        )
        from ..models.approval_principal import ApprovalPrincipal
        from ..models.approval_target import ApprovalTarget
        from ..models.approval_vote import ApprovalVote
        from ..models.metadata import Metadata
        from ..models.money import Money

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["approval"], d.pop("object"))
        if object_ != "approval":
            raise ValueError(f"object must match const 'approval', got '{object_}'")

        action = check_approval_action(d.pop("action"))

        action_class = check_action_class(d.pop("action_class"))

        status = check_approval_status(d.pop("status"))

        operation = ApprovalOperation.from_dict(d.pop("operation"))

        requested_by = ApprovalPrincipal.from_dict(d.pop("requested_by"))

        requested_at = datetime.datetime.fromisoformat(d.pop("requested_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        approvals_required = d.pop("approvals_required")

        approvals_received = d.pop("approvals_received")

        approvals = []
        _approvals = d.pop("approvals")
        for approvals_item_data in _approvals:
            approvals_item = ApprovalVote.from_dict(approvals_item_data)

            approvals.append(approvals_item)

        def _parse_amount(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                amount_type_0 = Money.from_dict(data)

                return amount_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        amount = _parse_amount(d.pop("amount"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_target(data: object) -> ApprovalTarget | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                target_type_0 = ApprovalTarget.from_dict(data)

                return target_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApprovalTarget | None | Unset, data)

        target = _parse_target(d.pop("target", UNSET))

        def _parse_payload(data: object) -> ApprovalPayloadType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payload_type_0 = ApprovalPayloadType0.from_dict(data)

                return payload_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApprovalPayloadType0 | None | Unset, data)

        payload = _parse_payload(d.pop("payload", UNSET))

        def _parse_evidence(data: object) -> ApprovalEvidenceType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                evidence_type_0 = ApprovalEvidenceType0.from_dict(data)

                return evidence_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApprovalEvidenceType0 | None | Unset, data)

        evidence = _parse_evidence(d.pop("evidence", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        def _parse_reminded_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reminded_at_type_0 = datetime.datetime.fromisoformat(data)

                return reminded_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        reminded_at = _parse_reminded_at(d.pop("reminded_at", UNSET))

        def _parse_escalated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                escalated_at_type_0 = datetime.datetime.fromisoformat(data)

                return escalated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        escalated_at = _parse_escalated_at(d.pop("escalated_at", UNSET))

        def _parse_decision(data: object) -> ApprovalDecision | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                decision_type_0 = ApprovalDecision.from_dict(data)

                return decision_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApprovalDecision | None | Unset, data)

        decision = _parse_decision(d.pop("decision", UNSET))

        def _parse_cancelled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)

                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelled_at", UNSET))

        def _parse_executed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                executed_at_type_0 = datetime.datetime.fromisoformat(data)

                return executed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        executed_at = _parse_executed_at(d.pop("executed_at", UNSET))

        def _parse_executed_by(data: object) -> ApprovalPrincipal | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                executed_by_type_0 = ApprovalPrincipal.from_dict(data)

                return executed_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApprovalPrincipal | None | Unset, data)

        executed_by = _parse_executed_by(d.pop("executed_by", UNSET))

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

        approval = cls(
            id=id,
            object_=object_,
            action=action,
            action_class=action_class,
            status=status,
            operation=operation,
            requested_by=requested_by,
            requested_at=requested_at,
            expires_at=expires_at,
            approvals_required=approvals_required,
            approvals_received=approvals_received,
            approvals=approvals,
            amount=amount,
            created_at=created_at,
            updated_at=updated_at,
            target=target,
            payload=payload,
            evidence=evidence,
            reason=reason,
            reminded_at=reminded_at,
            escalated_at=escalated_at,
            decision=decision,
            cancelled_at=cancelled_at,
            executed_at=executed_at,
            executed_by=executed_by,
            metadata=metadata,
        )

        approval.additional_properties = d
        return approval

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
