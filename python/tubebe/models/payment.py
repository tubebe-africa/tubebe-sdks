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

from ..models.evidence_tier import EvidenceTier, check_evidence_tier
from ..models.payment_mode import PaymentMode, check_payment_mode
from ..models.payment_purpose import PaymentPurpose, check_payment_purpose
from ..models.payment_status import PaymentStatus, check_payment_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.destination_ref import DestinationRef
    from ..models.label import Label
    from ..models.metadata import Metadata
    from ..models.money import Money
    from ..models.payment_initiation import PaymentInitiation
    from ..models.payment_review import PaymentReview


T = TypeVar("T", bound="Payment")


@_attrs_define
class Payment:
    """The Payment trade object (ADR-RAIL-01): one object from request to reconciliation, visible to its buyer and supplier
    only. It links to the trade (trade_id, once a trade exists) and optionally the invoice. A payment never completes a
    trade and never changes its value or GTV (ADR-TRD-01).

    """

    id: str
    object_: Literal["payment"]
    mode: PaymentMode
    """ ADR-RAIL-01 section 2. Chosen by the server from the flags of the payer, the payee and the environment; a
    preferred_mode is a hint only. Each mode has its own feature flag, off in production. tubebe_revenue (DS-173): a
    prepaid top-up paid into Tubebe's own revenue account (never the client-collection account); never chosen for a
    trade payment. """
    purpose: PaymentPurpose
    """ trade - an invoice or a trade between a buyer and a supplier; prepaid_topup (DS-173, R-6) - a prepaid
    service-credit top-up paid to Tubebe: the payer is buyer_id, there is no supplier, invoice or trade. Started by
    the billing top-up flow, never by POST /payments. fee_invoice (migration 0160) - a payment of the payer's month-
    end Tubebe invoice (invoice_id) to Tubebe's seller organisation (supplier_id), into Tubebe's revenue account;
    started by POST /billing/invoices/{invoice_id}/payments, never by POST /payments. """
    status: PaymentStatus
    """ ADR-RAIL-01 section 3. Paid from recheck_verified (an independent re-query agrees); settled = matched on a
    bank or provider statement; pending_review (timeout, outage, unknown result, conflicting evidence, late money)
    is never paid. disputed, refunded and reversed arrive with W1-2b. Clients must tolerate new values. """
    status_label: Label
    """ User-facing text in English and Kiswahili (advised register """
    evidence_tier: EvidenceTier | None
    """ The highest tier recorded for the payment; null before any evidence. """
    buyer_id: str
    supplier_id: None | str
    """ The payee organisation; null for a prepaid top-up (Tubebe is the payee). """
    trade_id: None | str
    """ The one trade ID (DS-156), set once and never changed. """
    invoice_id: None | str
    amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    amount_confirmed: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    cash_on_delivery: bool
    """ Cash on delivery (cod_enabled): evidence is a cash declaration, attested and never verified. """
    instalments_allowed: bool
    initiation: None | PaymentInitiation
    """ The M-Pesa prompt or card checkout initiation, when the payment has one (null otherwise). """
    created_at: datetime.datetime
    updated_at: datetime.datetime
    collection_reference: None | str | Unset = UNSET
    """ Controlled collection: the M-Pesa account number / bank reference, TB + 8 Crockford base-32 + a check
    character. """
    destination: DestinationRef | None | Unset = UNSET
    """ Merchant-direct: the supplier destination version pinned to this payment (a later change never redirects
    it). """
    due_at: datetime.datetime | None | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    """ When an unpaid instruction lapses (due_at). Never while a provider outcome is unknown. """
    review: None | PaymentReview | Unset = UNSET
    """ Set while status is pending_review. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.destination_ref import DestinationRef
        from ..models.payment_initiation import PaymentInitiation
        from ..models.payment_review import PaymentReview

        id = self.id

        object_ = self.object_

        mode: str = self.mode

        purpose: str = self.purpose

        status: str = self.status

        status_label = self.status_label.to_dict()

        evidence_tier: None | str
        if isinstance(self.evidence_tier, str):
            evidence_tier = self.evidence_tier
        else:
            evidence_tier = self.evidence_tier

        buyer_id = self.buyer_id

        supplier_id: None | str
        supplier_id = self.supplier_id

        trade_id: None | str
        trade_id = self.trade_id

        invoice_id: None | str
        invoice_id = self.invoice_id

        amount = self.amount.to_dict()

        amount_confirmed = self.amount_confirmed.to_dict()

        cash_on_delivery = self.cash_on_delivery

        instalments_allowed = self.instalments_allowed

        initiation: dict[str, Any] | None
        if isinstance(self.initiation, PaymentInitiation):
            initiation = self.initiation.to_dict()
        else:
            initiation = self.initiation

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        collection_reference: None | str | Unset
        if isinstance(self.collection_reference, Unset):
            collection_reference = UNSET
        else:
            collection_reference = self.collection_reference

        destination: dict[str, Any] | None | Unset
        if isinstance(self.destination, Unset):
            destination = UNSET
        elif isinstance(self.destination, DestinationRef):
            destination = self.destination.to_dict()
        else:
            destination = self.destination

        due_at: None | str | Unset
        if isinstance(self.due_at, Unset):
            due_at = UNSET
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        review: dict[str, Any] | None | Unset
        if isinstance(self.review, Unset):
            review = UNSET
        elif isinstance(self.review, PaymentReview):
            review = self.review.to_dict()
        else:
            review = self.review

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "mode": mode,
                "purpose": purpose,
                "status": status,
                "status_label": status_label,
                "evidence_tier": evidence_tier,
                "buyer_id": buyer_id,
                "supplier_id": supplier_id,
                "trade_id": trade_id,
                "invoice_id": invoice_id,
                "amount": amount,
                "amount_confirmed": amount_confirmed,
                "cash_on_delivery": cash_on_delivery,
                "instalments_allowed": instalments_allowed,
                "initiation": initiation,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if collection_reference is not UNSET:
            field_dict["collection_reference"] = collection_reference
        if destination is not UNSET:
            field_dict["destination"] = destination
        if due_at is not UNSET:
            field_dict["due_at"] = due_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if review is not UNSET:
            field_dict["review"] = review
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.destination_ref import DestinationRef
        from ..models.label import Label
        from ..models.metadata import Metadata
        from ..models.money import Money
        from ..models.payment_initiation import PaymentInitiation
        from ..models.payment_review import PaymentReview

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["payment"], d.pop("object"))
        if object_ != "payment":
            raise ValueError(f"object must match const 'payment', got '{object_}'")

        mode = check_payment_mode(d.pop("mode"))

        purpose = check_payment_purpose(d.pop("purpose"))

        status = check_payment_status(d.pop("status"))

        status_label = Label.from_dict(d.pop("status_label"))

        def _parse_evidence_tier(data: object) -> EvidenceTier | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                evidence_tier_type_0 = check_evidence_tier(data)

                return evidence_tier_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EvidenceTier | None, data)

        evidence_tier = _parse_evidence_tier(d.pop("evidence_tier"))

        buyer_id = d.pop("buyer_id")

        def _parse_supplier_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        supplier_id = _parse_supplier_id(d.pop("supplier_id"))

        def _parse_trade_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        trade_id = _parse_trade_id(d.pop("trade_id"))

        def _parse_invoice_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invoice_id = _parse_invoice_id(d.pop("invoice_id"))

        amount = Money.from_dict(d.pop("amount"))

        amount_confirmed = Money.from_dict(d.pop("amount_confirmed"))

        cash_on_delivery = d.pop("cash_on_delivery")

        instalments_allowed = d.pop("instalments_allowed")

        def _parse_initiation(data: object) -> None | PaymentInitiation:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                initiation_type_0 = PaymentInitiation.from_dict(data)

                return initiation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PaymentInitiation, data)

        initiation = _parse_initiation(d.pop("initiation"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_collection_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        collection_reference = _parse_collection_reference(
            d.pop("collection_reference", UNSET)
        )

        def _parse_destination(data: object) -> DestinationRef | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                destination_type_0 = DestinationRef.from_dict(data)

                return destination_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DestinationRef | None | Unset, data)

        destination = _parse_destination(d.pop("destination", UNSET))

        def _parse_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_at_type_0 = datetime.datetime.fromisoformat(data)

                return due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        due_at = _parse_due_at(d.pop("due_at", UNSET))

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        def _parse_review(data: object) -> None | PaymentReview | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                review_type_0 = PaymentReview.from_dict(data)

                return review_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PaymentReview | Unset, data)

        review = _parse_review(d.pop("review", UNSET))

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

        payment = cls(
            id=id,
            object_=object_,
            mode=mode,
            purpose=purpose,
            status=status,
            status_label=status_label,
            evidence_tier=evidence_tier,
            buyer_id=buyer_id,
            supplier_id=supplier_id,
            trade_id=trade_id,
            invoice_id=invoice_id,
            amount=amount,
            amount_confirmed=amount_confirmed,
            cash_on_delivery=cash_on_delivery,
            instalments_allowed=instalments_allowed,
            initiation=initiation,
            created_at=created_at,
            updated_at=updated_at,
            collection_reference=collection_reference,
            destination=destination,
            due_at=due_at,
            expires_at=expires_at,
            review=review,
            metadata=metadata,
        )

        payment.additional_properties = d
        return payment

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
