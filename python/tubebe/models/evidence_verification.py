# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.evidence_verification_object import (
    EvidenceVerificationObject,
    check_evidence_verification_object,
)
from ..models.evidence_verification_state import (
    EvidenceVerificationState,
    check_evidence_verification_state,
)

if TYPE_CHECKING:
    from ..models.evidence_check import EvidenceCheck
    from ..models.evidence_cosignature import EvidenceCosignature


T = TypeVar("T", bound="EvidenceVerification")


@_attrs_define
class EvidenceVerification:
    """The offline verifier's answer, run by Tubebe with its trust material. A convenience: the independent check is
    tubebe-verify with the material of GET /evidence/trust, and it must not trust this answer. not_anchored: no
    receipted checkpoint yet. pending: in the log, not yet time-stamped by a service whose receipt verifies here (or
    fewer witnesses than the policy needs). confirmed: a service's receipt verifies. proof_invalid: a step failed.
    unknown_key: the checkpoint or receipt is signed by a key the verifier does not trust. revoked_access: the evidence
    was erased or its access revoked. source_untrusted: the envelope says its source is untrusted.

    """

    object_: EvidenceVerificationObject
    state: EvidenceVerificationState
    origin: None | str
    """ The log's origin line, for example tubebe.africa/evidence-log/sandbox. """
    key_id: None | str
    tree_size: int | None
    checks: list[EvidenceCheck]
    cosignatures: list[EvidenceCosignature]
    """ The witness cosignatures that verified against the witness policy. """
    proves: str
    """ What a proof says, and what it does not. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_: str = self.object_

        state: str = self.state

        origin: None | str
        origin = self.origin

        key_id: None | str
        key_id = self.key_id

        tree_size: int | None
        tree_size = self.tree_size

        checks = []
        for checks_item_data in self.checks:
            checks_item = checks_item_data.to_dict()
            checks.append(checks_item)

        cosignatures = []
        for cosignatures_item_data in self.cosignatures:
            cosignatures_item = cosignatures_item_data.to_dict()
            cosignatures.append(cosignatures_item)

        proves = self.proves

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "state": state,
                "origin": origin,
                "key_id": key_id,
                "tree_size": tree_size,
                "checks": checks,
                "cosignatures": cosignatures,
                "proves": proves,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.evidence_check import EvidenceCheck
        from ..models.evidence_cosignature import EvidenceCosignature

        d = dict(src_dict)
        object_ = check_evidence_verification_object(d.pop("object"))

        state = check_evidence_verification_state(d.pop("state"))

        def _parse_origin(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        origin = _parse_origin(d.pop("origin"))

        def _parse_key_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key_id = _parse_key_id(d.pop("key_id"))

        def _parse_tree_size(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        tree_size = _parse_tree_size(d.pop("tree_size"))

        checks = []
        _checks = d.pop("checks")
        for checks_item_data in _checks:
            checks_item = EvidenceCheck.from_dict(checks_item_data)

            checks.append(checks_item)

        cosignatures = []
        _cosignatures = d.pop("cosignatures")
        for cosignatures_item_data in _cosignatures:
            cosignatures_item = EvidenceCosignature.from_dict(cosignatures_item_data)

            cosignatures.append(cosignatures_item)

        proves = d.pop("proves")

        evidence_verification = cls(
            object_=object_,
            state=state,
            origin=origin,
            key_id=key_id,
            tree_size=tree_size,
            checks=checks,
            cosignatures=cosignatures,
            proves=proves,
        )

        evidence_verification.additional_properties = d
        return evidence_verification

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
