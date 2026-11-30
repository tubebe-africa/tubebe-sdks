# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.evidence_anchor import EvidenceAnchor
    from ..models.evidence_envelope import EvidenceEnvelope


T = TypeVar("T", bound="EvidenceBundle")


@_attrs_define
class EvidenceBundle:
    """A proof bundle (version 2), JSON form; GET /evidence/{evidence_id}/bundle with Accept application/cbor gives the
    CBOR form, which tubebe-verify also reads. It holds the per-evidence nonce: whoever has the bundle can link the
    record to the log, so share it only with whom you choose to.

    """

    version: int
    """ The bundle format: 2 (1 is still read). """
    envelope: EvidenceEnvelope
    """ The canonical half of the evidence (references and classes, never values); its CBOR encoding is what the
    log's leaf commits to. """
    domain: str
    nonce: str
    """ The 32-byte secret mixed into the log's leaf. """
    leaf_index: int
    tree_size: int
    inclusion_path: list[str] | None
    checkpoint: None | str
    """ The checkpoint as a signed note, with any witness cosignature lines. """
    receipt: None | str
    """ The inclusion receipt (COSE_Sign1, RFC 9942). """
    anchors: list[EvidenceAnchor] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        envelope = self.envelope.to_dict()

        domain = self.domain

        nonce = self.nonce

        leaf_index = self.leaf_index

        tree_size = self.tree_size

        inclusion_path: list[str] | None
        if isinstance(self.inclusion_path, list):
            inclusion_path = self.inclusion_path

        else:
            inclusion_path = self.inclusion_path

        checkpoint: None | str
        checkpoint = self.checkpoint

        receipt: None | str
        receipt = self.receipt

        anchors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.anchors, Unset):
            anchors = []
            for anchors_item_data in self.anchors:
                anchors_item = anchors_item_data.to_dict()
                anchors.append(anchors_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "envelope": envelope,
                "domain": domain,
                "nonce": nonce,
                "leaf_index": leaf_index,
                "tree_size": tree_size,
                "inclusion_path": inclusion_path,
                "checkpoint": checkpoint,
                "receipt": receipt,
            }
        )
        if anchors is not UNSET:
            field_dict["anchors"] = anchors

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.evidence_anchor import EvidenceAnchor
        from ..models.evidence_envelope import EvidenceEnvelope

        d = dict(src_dict)
        version = d.pop("version")

        envelope = EvidenceEnvelope.from_dict(d.pop("envelope"))

        domain = d.pop("domain")

        nonce = d.pop("nonce")

        leaf_index = d.pop("leaf_index")

        tree_size = d.pop("tree_size")

        def _parse_inclusion_path(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                inclusion_path_type_0 = cast(list[str], data)

                return inclusion_path_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        inclusion_path = _parse_inclusion_path(d.pop("inclusion_path"))

        def _parse_checkpoint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        checkpoint = _parse_checkpoint(d.pop("checkpoint"))

        def _parse_receipt(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        receipt = _parse_receipt(d.pop("receipt"))

        _anchors = d.pop("anchors", UNSET)
        anchors: list[EvidenceAnchor] | Unset = UNSET
        if _anchors is not UNSET:
            anchors = []
            for anchors_item_data in _anchors:
                anchors_item = EvidenceAnchor.from_dict(anchors_item_data)

                anchors.append(anchors_item)

        evidence_bundle = cls(
            version=version,
            envelope=envelope,
            domain=domain,
            nonce=nonce,
            leaf_index=leaf_index,
            tree_size=tree_size,
            inclusion_path=inclusion_path,
            checkpoint=checkpoint,
            receipt=receipt,
            anchors=anchors,
        )

        evidence_bundle.additional_properties = d
        return evidence_bundle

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
