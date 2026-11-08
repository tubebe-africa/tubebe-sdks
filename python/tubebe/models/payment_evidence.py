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
from ..models.payment_evidence_kind import (
    PaymentEvidenceKind,
    check_payment_evidence_kind,
)
from ..models.payment_evidence_provider_type_1 import (
    PaymentEvidenceProviderType1,
    check_payment_evidence_provider_type_1,
)
from ..models.payment_evidence_provider_type_2_type_1 import (
    PaymentEvidenceProviderType2Type1,
    check_payment_evidence_provider_type_2_type_1,
)
from ..models.payment_evidence_provider_type_3_type_1 import (
    PaymentEvidenceProviderType3Type1,
    check_payment_evidence_provider_type_3_type_1,
)
from ..models.payment_evidence_source import (
    PaymentEvidenceSource,
    check_payment_evidence_source,
)
from ..models.payment_evidence_status import (
    PaymentEvidenceStatus,
    check_payment_evidence_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.label import Label
    from ..models.money import Money


T = TypeVar("T", bound="PaymentEvidence")


@_attrs_define
class PaymentEvidence:
    """One item of evidence (append-only). A buyer's claim, a cash declaration and a supplier's acknowledgement are
    recorded with their tier and never verified by Tubebe.

    """

    id: str
    object_: Literal["payment_evidence"]
    payment_id: str
    kind: PaymentEvidenceKind
    tier: EvidenceTier
    """ The evidence tiers, in increasing order of trust. Only recheck_verified and statement_reconciled can make a
    payment paid. """
    tier_label: Label
    """ User-facing text in English and Kiswahili. Never shown by colour alone. """
    source: PaymentEvidenceSource
    amount: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    allocated: Money
    """ A monetary amount. `amount` is a decimal string, never a float. """
    status: PaymentEvidenceStatus
    received_at: datetime.datetime
    provider: (
        None
        | PaymentEvidenceProviderType1
        | PaymentEvidenceProviderType2Type1
        | PaymentEvidenceProviderType3Type1
        | Unset
    ) = UNSET
    provider_txn_id: None | str | Unset = UNSET
    """ MpesaReceiptNumber / TransID, Jenga transactionId or Paystack reference. Unique per provider. """
    provider_reference: None | str | Unset = UNSET
    """ The code a buyer or supplier quoted (matching only). """
    payer_phone_last3: None | str | Unset = UNSET
    file_id: None | str | Unset = UNSET
    delivery_id: None | str | Unset = UNSET
    note: None | str | Unset = UNSET
    occurred_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        payment_id = self.payment_id

        kind: str = self.kind

        tier: str = self.tier

        tier_label = self.tier_label.to_dict()

        source: str = self.source

        amount = self.amount.to_dict()

        allocated = self.allocated.to_dict()

        status: str = self.status

        received_at = self.received_at.isoformat()

        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        elif (
            isinstance(self.provider, str)
            or isinstance(self.provider, str)
            or isinstance(self.provider, str)
        ):
            provider = self.provider
        else:
            provider = self.provider

        provider_txn_id: None | str | Unset
        if isinstance(self.provider_txn_id, Unset):
            provider_txn_id = UNSET
        else:
            provider_txn_id = self.provider_txn_id

        provider_reference: None | str | Unset
        if isinstance(self.provider_reference, Unset):
            provider_reference = UNSET
        else:
            provider_reference = self.provider_reference

        payer_phone_last3: None | str | Unset
        if isinstance(self.payer_phone_last3, Unset):
            payer_phone_last3 = UNSET
        else:
            payer_phone_last3 = self.payer_phone_last3

        file_id: None | str | Unset
        if isinstance(self.file_id, Unset):
            file_id = UNSET
        else:
            file_id = self.file_id

        delivery_id: None | str | Unset
        if isinstance(self.delivery_id, Unset):
            delivery_id = UNSET
        else:
            delivery_id = self.delivery_id

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        occurred_at: None | str | Unset
        if isinstance(self.occurred_at, Unset):
            occurred_at = UNSET
        elif isinstance(self.occurred_at, datetime.datetime):
            occurred_at = self.occurred_at.isoformat()
        else:
            occurred_at = self.occurred_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "payment_id": payment_id,
                "kind": kind,
                "tier": tier,
                "tier_label": tier_label,
                "source": source,
                "amount": amount,
                "allocated": allocated,
                "status": status,
                "received_at": received_at,
            }
        )
        if provider is not UNSET:
            field_dict["provider"] = provider
        if provider_txn_id is not UNSET:
            field_dict["provider_txn_id"] = provider_txn_id
        if provider_reference is not UNSET:
            field_dict["provider_reference"] = provider_reference
        if payer_phone_last3 is not UNSET:
            field_dict["payer_phone_last3"] = payer_phone_last3
        if file_id is not UNSET:
            field_dict["file_id"] = file_id
        if delivery_id is not UNSET:
            field_dict["delivery_id"] = delivery_id
        if note is not UNSET:
            field_dict["note"] = note
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.label import Label
        from ..models.money import Money

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["payment_evidence"], d.pop("object"))
        if object_ != "payment_evidence":
            raise ValueError(
                f"object must match const 'payment_evidence', got '{object_}'"
            )

        payment_id = d.pop("payment_id")

        kind = check_payment_evidence_kind(d.pop("kind"))

        tier = check_evidence_tier(d.pop("tier"))

        tier_label = Label.from_dict(d.pop("tier_label"))

        source = check_payment_evidence_source(d.pop("source"))

        amount = Money.from_dict(d.pop("amount"))

        allocated = Money.from_dict(d.pop("allocated"))

        status = check_payment_evidence_status(d.pop("status"))

        received_at = datetime.datetime.fromisoformat(d.pop("received_at"))

        def _parse_provider(
            data: object,
        ) -> (
            None
            | PaymentEvidenceProviderType1
            | PaymentEvidenceProviderType2Type1
            | PaymentEvidenceProviderType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                provider_type_1 = check_payment_evidence_provider_type_1(data)

                return provider_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                provider_type_2_type_1 = check_payment_evidence_provider_type_2_type_1(
                    data
                )

                return provider_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                provider_type_3_type_1 = check_payment_evidence_provider_type_3_type_1(
                    data
                )

                return provider_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PaymentEvidenceProviderType1
                | PaymentEvidenceProviderType2Type1
                | PaymentEvidenceProviderType3Type1
                | Unset,
                data,
            )

        provider = _parse_provider(d.pop("provider", UNSET))

        def _parse_provider_txn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_txn_id = _parse_provider_txn_id(d.pop("provider_txn_id", UNSET))

        def _parse_provider_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_reference = _parse_provider_reference(
            d.pop("provider_reference", UNSET)
        )

        def _parse_payer_phone_last3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payer_phone_last3 = _parse_payer_phone_last3(d.pop("payer_phone_last3", UNSET))

        def _parse_file_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_id = _parse_file_id(d.pop("file_id", UNSET))

        def _parse_delivery_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_id = _parse_delivery_id(d.pop("delivery_id", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        def _parse_occurred_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                occurred_at_type_0 = datetime.datetime.fromisoformat(data)

                return occurred_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        occurred_at = _parse_occurred_at(d.pop("occurred_at", UNSET))

        payment_evidence = cls(
            id=id,
            object_=object_,
            payment_id=payment_id,
            kind=kind,
            tier=tier,
            tier_label=tier_label,
            source=source,
            amount=amount,
            allocated=allocated,
            status=status,
            received_at=received_at,
            provider=provider,
            provider_txn_id=provider_txn_id,
            provider_reference=provider_reference,
            payer_phone_last3=payer_phone_last3,
            file_id=file_id,
            delivery_id=delivery_id,
            note=note,
            occurred_at=occurred_at,
        )

        payment_evidence.additional_properties = d
        return payment_evidence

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
