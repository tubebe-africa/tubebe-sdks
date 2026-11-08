# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.connector_features_additional_property import (
    ConnectorFeaturesAdditionalProperty,
    check_connector_features_additional_property,
)

T = TypeVar("T", bound="ConnectorFeatures")


@_attrs_define
class ConnectorFeatures:
    """The questions integrators ask first, each supported, unsupported or not_applicable: partial_acceptance,
    partial_shipment, backorders, credit_notes, lot_and_expiry, serials, kra_pin, etims_references, stock_snapshots,
    stock_of_record_external, price_lists, units_of_measure. A key that is absent is not declared. Clients must tolerate
    new keys.

    """

    additional_properties: dict[str, ConnectorFeaturesAdditionalProperty] = (
        _attrs_field(init=False, factory=dict)
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        connector_features = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = check_connector_features_additional_property(
                prop_dict
            )

            additional_properties[prop_name] = additional_property

        connector_features.additional_properties = additional_properties
        return connector_features

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ConnectorFeaturesAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ConnectorFeaturesAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
