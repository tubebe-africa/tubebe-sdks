# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connector_readiness_evidence_item_kind import (
    ConnectorReadinessEvidenceItemKind,
    check_connector_readiness_evidence_item_kind,
)
from ..models.connector_readiness_evidence_item_scope import (
    ConnectorReadinessEvidenceItemScope,
    check_connector_readiness_evidence_item_scope,
)

T = TypeVar("T", bound="ConnectorReadinessEvidenceItem")


@_attrs_define
class ConnectorReadinessEvidenceItem:
    kind: ConnectorReadinessEvidenceItemKind
    environment: str
    """ Where it ran: the vendor contract, a vendor build in Tubebe's CI, the vendor's test environment or an
    authorised customer system. """
    scope: ConnectorReadinessEvidenceItemScope
    result: str
    ref: str
    """ The run or report that holds the proof. """
    date: datetime.date
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        environment = self.environment

        scope: str = self.scope

        result = self.result

        ref = self.ref

        date = self.date.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "environment": environment,
                "scope": scope,
                "result": result,
                "ref": ref,
                "date": date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = check_connector_readiness_evidence_item_kind(d.pop("kind"))

        environment = d.pop("environment")

        scope = check_connector_readiness_evidence_item_scope(d.pop("scope"))

        result = d.pop("result")

        ref = d.pop("ref")

        date = datetime.date.fromisoformat(d.pop("date"))

        connector_readiness_evidence_item = cls(
            kind=kind,
            environment=environment,
            scope=scope,
            result=result,
            ref=ref,
            date=date,
        )

        connector_readiness_evidence_item.additional_properties = d
        return connector_readiness_evidence_item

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
