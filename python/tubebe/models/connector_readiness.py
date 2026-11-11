# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connector_readiness_state import (
    ConnectorReadinessState,
    check_connector_readiness_state,
)

if TYPE_CHECKING:
    from ..models.connector_readiness_evidence_item import (
        ConnectorReadinessEvidenceItem,
    )


T = TypeVar("T", bound="ConnectorReadiness")


@_attrs_define
class ConnectorReadiness:
    """How far this connector version has been proven, with the evidence. label is written by Tubebe from the state and the
    evidence and is the only status text to show: until a run on an authorised customer system it starts "Contract-
    tested — awaiting live <system> validation". certification_pending and certified come only from the certificate
    register (a signed certificate for this exact version), never from the manifest. Present on every connector Tubebe
    publishes; clients must tolerate its absence on others and new state values.

    """

    state: ConnectorReadinessState
    system: str
    """ The system's name as the label uses it. """
    label: str
    evidence: list[ConnectorReadinessEvidenceItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: str = self.state

        system = self.system

        label = self.label

        evidence = []
        for evidence_item_data in self.evidence:
            evidence_item = evidence_item_data.to_dict()
            evidence.append(evidence_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
                "system": system,
                "label": label,
                "evidence": evidence,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connector_readiness_evidence_item import (
            ConnectorReadinessEvidenceItem,
        )

        d = dict(src_dict)
        state = check_connector_readiness_state(d.pop("state"))

        system = d.pop("system")

        label = d.pop("label")

        evidence = []
        _evidence = d.pop("evidence")
        for evidence_item_data in _evidence:
            evidence_item = ConnectorReadinessEvidenceItem.from_dict(evidence_item_data)

            evidence.append(evidence_item)

        connector_readiness = cls(
            state=state,
            system=system,
            label=label,
            evidence=evidence,
        )

        connector_readiness.additional_properties = d
        return connector_readiness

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
