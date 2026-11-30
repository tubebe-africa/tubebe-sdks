# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.evidence_trust_object import (
    EvidenceTrustObject,
    check_evidence_trust_object,
)

if TYPE_CHECKING:
    from ..models.evidence_jwk import EvidenceJWK
    from ..models.evidence_trust_notaries import EvidenceTrustNotaries
    from ..models.evidence_trust_witness_policy import EvidenceTrustWitnessPolicy


T = TypeVar("T", bound="EvidenceTrust")


@_attrs_define
class EvidenceTrust:
    """The public material an independent verifier needs: the log's public keys (the -keys file of tubebe-verify), the
    witness policy (-witnesses) and the time-stamping services' public material (-rekor-key, -tsa-ca). Fetch it once,
    keep it, and compare it with what Tubebe publishes elsewhere: a verifier that takes the keys from the same answer as
    the proof checks nothing independently.

    """

    object_: EvidenceTrustObject
    log_keys: list[EvidenceJWK]
    witness_policy: EvidenceTrustWitnessPolicy
    notaries: EvidenceTrustNotaries
    verifier: str
    proves: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_: str = self.object_

        log_keys = []
        for log_keys_item_data in self.log_keys:
            log_keys_item = log_keys_item_data.to_dict()
            log_keys.append(log_keys_item)

        witness_policy = self.witness_policy.to_dict()

        notaries = self.notaries.to_dict()

        verifier = self.verifier

        proves = self.proves

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "log_keys": log_keys,
                "witness_policy": witness_policy,
                "notaries": notaries,
                "verifier": verifier,
                "proves": proves,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.evidence_jwk import EvidenceJWK
        from ..models.evidence_trust_notaries import (
            EvidenceTrustNotaries,
        )
        from ..models.evidence_trust_witness_policy import (
            EvidenceTrustWitnessPolicy,
        )

        d = dict(src_dict)
        object_ = check_evidence_trust_object(d.pop("object"))

        log_keys = []
        _log_keys = d.pop("log_keys")
        for log_keys_item_data in _log_keys:
            log_keys_item = EvidenceJWK.from_dict(log_keys_item_data)

            log_keys.append(log_keys_item)

        witness_policy = EvidenceTrustWitnessPolicy.from_dict(d.pop("witness_policy"))

        notaries = EvidenceTrustNotaries.from_dict(d.pop("notaries"))

        verifier = d.pop("verifier")

        proves = d.pop("proves")

        evidence_trust = cls(
            object_=object_,
            log_keys=log_keys,
            witness_policy=witness_policy,
            notaries=notaries,
            verifier=verifier,
            proves=proves,
        )

        evidence_trust.additional_properties = d
        return evidence_trust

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
