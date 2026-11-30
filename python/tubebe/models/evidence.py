# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.evidence_anchoring import EvidenceAnchoring, check_evidence_anchoring
from ..models.evidence_object import EvidenceObject, check_evidence_object

if TYPE_CHECKING:
    from ..models.evidence_checkpoint import EvidenceCheckpoint
    from ..models.evidence_notary import EvidenceNotary
    from ..models.evidence_record import EvidenceRecord
    from ..models.evidence_verification import EvidenceVerification


T = TypeVar("T", bound="Evidence")


@_attrs_define
class Evidence:
    """The evidence of one record. anchoring is the state of the log entry (not_anchored, pending, confirmed, and
    revoked_access after an erasure). record_matches says whether the record, as stored now, still has the fingerprint
    that was anchored (null when the record is gone or the evidence erased). verification is Tubebe's run of the offline
    verifier (GET /evidence/{evidence_id} only; null in lists, and when no verification material is configured).

    """

    object_: EvidenceObject
    id: str
    record: EvidenceRecord | None
    evidence_type: str
    """ delivery.recorded, verification.recorded or trace_event.recorded. """
    owner: bool
    """ True when your organisation wrote the record; false when you are another party to it. """
    anchoring: EvidenceAnchoring
    lifecycle: str
    """ The envelope's lifecycle state (committed_offchain, queued, submitted, included, finality_confirmed,
    independently_verified, retrying, temporarily_unavailable, quarantined, superseded_by_correction,
    revoked_access). """
    created_at: datetime.datetime
    erased_at: datetime.datetime | None
    record_matches: bool | None
    checkpoint: EvidenceCheckpoint | None
    notaries: list[EvidenceNotary]
    verification: EvidenceVerification | None
    proves: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.evidence_checkpoint import EvidenceCheckpoint
        from ..models.evidence_record import EvidenceRecord
        from ..models.evidence_verification import EvidenceVerification

        object_: str = self.object_

        id = self.id

        record: dict[str, Any] | None
        if isinstance(self.record, EvidenceRecord):
            record = self.record.to_dict()
        else:
            record = self.record

        evidence_type = self.evidence_type

        owner = self.owner

        anchoring: str = self.anchoring

        lifecycle = self.lifecycle

        created_at = self.created_at.isoformat()

        erased_at: None | str
        if isinstance(self.erased_at, datetime.datetime):
            erased_at = self.erased_at.isoformat()
        else:
            erased_at = self.erased_at

        record_matches: bool | None
        record_matches = self.record_matches

        checkpoint: dict[str, Any] | None
        if isinstance(self.checkpoint, EvidenceCheckpoint):
            checkpoint = self.checkpoint.to_dict()
        else:
            checkpoint = self.checkpoint

        notaries = []
        for notaries_item_data in self.notaries:
            notaries_item = notaries_item_data.to_dict()
            notaries.append(notaries_item)

        verification: dict[str, Any] | None
        if isinstance(self.verification, EvidenceVerification):
            verification = self.verification.to_dict()
        else:
            verification = self.verification

        proves = self.proves

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "record": record,
                "evidence_type": evidence_type,
                "owner": owner,
                "anchoring": anchoring,
                "lifecycle": lifecycle,
                "created_at": created_at,
                "erased_at": erased_at,
                "record_matches": record_matches,
                "checkpoint": checkpoint,
                "notaries": notaries,
                "verification": verification,
                "proves": proves,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.evidence_checkpoint import EvidenceCheckpoint
        from ..models.evidence_notary import EvidenceNotary
        from ..models.evidence_record import EvidenceRecord
        from ..models.evidence_verification import EvidenceVerification

        d = dict(src_dict)
        object_ = check_evidence_object(d.pop("object"))

        id = d.pop("id")

        def _parse_record(data: object) -> EvidenceRecord | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                record_type_0 = EvidenceRecord.from_dict(data)

                return record_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EvidenceRecord | None, data)

        record = _parse_record(d.pop("record"))

        evidence_type = d.pop("evidence_type")

        owner = d.pop("owner")

        anchoring = check_evidence_anchoring(d.pop("anchoring"))

        lifecycle = d.pop("lifecycle")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_erased_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                erased_at_type_0 = datetime.datetime.fromisoformat(data)

                return erased_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        erased_at = _parse_erased_at(d.pop("erased_at"))

        def _parse_record_matches(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        record_matches = _parse_record_matches(d.pop("record_matches"))

        def _parse_checkpoint(data: object) -> EvidenceCheckpoint | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                checkpoint_type_0 = EvidenceCheckpoint.from_dict(data)

                return checkpoint_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EvidenceCheckpoint | None, data)

        checkpoint = _parse_checkpoint(d.pop("checkpoint"))

        notaries = []
        _notaries = d.pop("notaries")
        for notaries_item_data in _notaries:
            notaries_item = EvidenceNotary.from_dict(notaries_item_data)

            notaries.append(notaries_item)

        def _parse_verification(data: object) -> EvidenceVerification | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                verification_type_0 = EvidenceVerification.from_dict(data)

                return verification_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EvidenceVerification | None, data)

        verification = _parse_verification(d.pop("verification"))

        proves = d.pop("proves")

        evidence = cls(
            object_=object_,
            id=id,
            record=record,
            evidence_type=evidence_type,
            owner=owner,
            anchoring=anchoring,
            lifecycle=lifecycle,
            created_at=created_at,
            erased_at=erased_at,
            record_matches=record_matches,
            checkpoint=checkpoint,
            notaries=notaries,
            verification=verification,
            proves=proves,
        )

        evidence.additional_properties = d
        return evidence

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
