# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="EvidenceEnvelope")


@_attrs_define
class EvidenceEnvelope:
    """The canonical half of the evidence (references and classes, never values); its CBOR encoding is what the log's leaf
    commits to.

    """

    schema_version: str
    evidence_type: str
    canonicalisation_alg: str
    hash_alg: str
    evidence_id: str
    event_time: datetime.datetime
    received_time: datetime.datetime
    payload_digest: str
    """ SHA-256 of the record's fixed fields. """
    evidence_class: str
    provenance_confidence_class: str
    retention_class: str
    consent_purpose: str
    source_event_id: str | Unset = UNSET
    actor_ref: str | Unset = UNSET
    org_ref: str | Unset = UNSET
    device_ref: str | Unset = UNSET
    key_id: str | Unset = UNSET
    signature_ref: str | Unset = UNSET
    prior_evidence_ref: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        schema_version = self.schema_version

        evidence_type = self.evidence_type

        canonicalisation_alg = self.canonicalisation_alg

        hash_alg = self.hash_alg

        evidence_id = self.evidence_id

        event_time = self.event_time.isoformat()

        received_time = self.received_time.isoformat()

        payload_digest = self.payload_digest

        evidence_class = self.evidence_class

        provenance_confidence_class = self.provenance_confidence_class

        retention_class = self.retention_class

        consent_purpose = self.consent_purpose

        source_event_id = self.source_event_id

        actor_ref = self.actor_ref

        org_ref = self.org_ref

        device_ref = self.device_ref

        key_id = self.key_id

        signature_ref = self.signature_ref

        prior_evidence_ref = self.prior_evidence_ref

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "schema_version": schema_version,
                "evidence_type": evidence_type,
                "canonicalisation_alg": canonicalisation_alg,
                "hash_alg": hash_alg,
                "evidence_id": evidence_id,
                "event_time": event_time,
                "received_time": received_time,
                "payload_digest": payload_digest,
                "evidence_class": evidence_class,
                "provenance_confidence_class": provenance_confidence_class,
                "retention_class": retention_class,
                "consent_purpose": consent_purpose,
            }
        )
        if source_event_id is not UNSET:
            field_dict["source_event_id"] = source_event_id
        if actor_ref is not UNSET:
            field_dict["actor_ref"] = actor_ref
        if org_ref is not UNSET:
            field_dict["org_ref"] = org_ref
        if device_ref is not UNSET:
            field_dict["device_ref"] = device_ref
        if key_id is not UNSET:
            field_dict["key_id"] = key_id
        if signature_ref is not UNSET:
            field_dict["signature_ref"] = signature_ref
        if prior_evidence_ref is not UNSET:
            field_dict["prior_evidence_ref"] = prior_evidence_ref

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        schema_version = d.pop("schema_version")

        evidence_type = d.pop("evidence_type")

        canonicalisation_alg = d.pop("canonicalisation_alg")

        hash_alg = d.pop("hash_alg")

        evidence_id = d.pop("evidence_id")

        event_time = datetime.datetime.fromisoformat(d.pop("event_time"))

        received_time = datetime.datetime.fromisoformat(d.pop("received_time"))

        payload_digest = d.pop("payload_digest")

        evidence_class = d.pop("evidence_class")

        provenance_confidence_class = d.pop("provenance_confidence_class")

        retention_class = d.pop("retention_class")

        consent_purpose = d.pop("consent_purpose")

        source_event_id = d.pop("source_event_id", UNSET)

        actor_ref = d.pop("actor_ref", UNSET)

        org_ref = d.pop("org_ref", UNSET)

        device_ref = d.pop("device_ref", UNSET)

        key_id = d.pop("key_id", UNSET)

        signature_ref = d.pop("signature_ref", UNSET)

        prior_evidence_ref = d.pop("prior_evidence_ref", UNSET)

        evidence_envelope = cls(
            schema_version=schema_version,
            evidence_type=evidence_type,
            canonicalisation_alg=canonicalisation_alg,
            hash_alg=hash_alg,
            evidence_id=evidence_id,
            event_time=event_time,
            received_time=received_time,
            payload_digest=payload_digest,
            evidence_class=evidence_class,
            provenance_confidence_class=provenance_confidence_class,
            retention_class=retention_class,
            consent_purpose=consent_purpose,
            source_event_id=source_event_id,
            actor_ref=actor_ref,
            org_ref=org_ref,
            device_ref=device_ref,
            key_id=key_id,
            signature_ref=signature_ref,
            prior_evidence_ref=prior_evidence_ref,
        )

        evidence_envelope.additional_properties = d
        return evidence_envelope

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
