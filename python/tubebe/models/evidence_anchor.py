# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.evidence_anchor_status import (
    EvidenceAnchorStatus,
    check_evidence_anchor_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="EvidenceAnchor")


@_attrs_define
class EvidenceAnchor:
    provider: str
    status: EvidenceAnchorStatus
    checkpoint_hash: str
    """ SHA-256 of the checkpoint as the log signed it, without witness cosignature lines: what the service
    recorded. """
    reference: str | Unset = UNSET
    at: str | Unset = UNSET
    evidence: str | Unset = UNSET
    """ The service's own receipt, for the verifier to check against the service's public material. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        status: str = self.status

        checkpoint_hash = self.checkpoint_hash

        reference = self.reference

        at = self.at

        evidence = self.evidence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "status": status,
                "checkpoint_hash": checkpoint_hash,
            }
        )
        if reference is not UNSET:
            field_dict["reference"] = reference
        if at is not UNSET:
            field_dict["at"] = at
        if evidence is not UNSET:
            field_dict["evidence"] = evidence

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider = d.pop("provider")

        status = check_evidence_anchor_status(d.pop("status"))

        checkpoint_hash = d.pop("checkpoint_hash")

        reference = d.pop("reference", UNSET)

        at = d.pop("at", UNSET)

        evidence = d.pop("evidence", UNSET)

        evidence_anchor = cls(
            provider=provider,
            status=status,
            checkpoint_hash=checkpoint_hash,
            reference=reference,
            at=at,
            evidence=evidence,
        )

        evidence_anchor.additional_properties = d
        return evidence_anchor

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
