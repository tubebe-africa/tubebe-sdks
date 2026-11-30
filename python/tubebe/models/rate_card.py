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

from ..models.rate_card_status import RateCardStatus, check_rate_card_status
from ..models.vehicle_type import VehicleType, check_vehicle_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rate_card_rules import RateCardRules


T = TypeVar("T", bound="RateCard")


@_attrs_define
class RateCard:
    """One of your rate cards, at its current version. Only your organisation can read it."""

    id: str
    object_: Literal["rate_card"]
    organization_id: str
    name: str
    vehicle_type: VehicleType
    """ The vehicle a rate card is for. Clients must tolerate new values. """
    status: RateCardStatus
    """ One active card per vehicle type. """
    version: int
    """ The current version; a change of the rules is a new version. """
    version_id: str
    rules: RateCardRules
    """ The rules of one rate card version, all set by the carrier. Every amount is in KES with at most two decimals
    and never negative. A component that is null (or an empty band list) is not charged. Prices are VAT exclusive:
    VAT at the standard rate is added only when the carrier is VAT-registered. """
    vat_registered: bool
    """ Whether your organisation is VAT-registered (its organisation record): the calculator adds VAT only then.
    """
    created_at: datetime.datetime
    updated_at: datetime.datetime
    notes: None | str | Unset = UNSET
    """ The current version's notes. """
    version_created_by: str | Unset = UNSET
    """ The membership of the person who made the current version, or client:<id> for a machine client. """
    version_created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        organization_id = self.organization_id

        name = self.name

        vehicle_type: str = self.vehicle_type

        status: str = self.status

        version = self.version

        version_id = self.version_id

        rules = self.rules.to_dict()

        vat_registered = self.vat_registered

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        version_created_by = self.version_created_by

        version_created_at: str | Unset = UNSET
        if not isinstance(self.version_created_at, Unset):
            version_created_at = self.version_created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "organization_id": organization_id,
                "name": name,
                "vehicle_type": vehicle_type,
                "status": status,
                "version": version,
                "version_id": version_id,
                "rules": rules,
                "vat_registered": vat_registered,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if notes is not UNSET:
            field_dict["notes"] = notes
        if version_created_by is not UNSET:
            field_dict["version_created_by"] = version_created_by
        if version_created_at is not UNSET:
            field_dict["version_created_at"] = version_created_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.rate_card_rules import RateCardRules

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["rate_card"], d.pop("object"))
        if object_ != "rate_card":
            raise ValueError(f"object must match const 'rate_card', got '{object_}'")

        organization_id = d.pop("organization_id")

        name = d.pop("name")

        vehicle_type = check_vehicle_type(d.pop("vehicle_type"))

        status = check_rate_card_status(d.pop("status"))

        version = d.pop("version")

        version_id = d.pop("version_id")

        rules = RateCardRules.from_dict(d.pop("rules"))

        vat_registered = d.pop("vat_registered")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))

        version_created_by = d.pop("version_created_by", UNSET)

        _version_created_at = d.pop("version_created_at", UNSET)
        version_created_at: datetime.datetime | Unset
        if isinstance(_version_created_at, Unset):
            version_created_at = UNSET
        else:
            version_created_at = datetime.datetime.fromisoformat(_version_created_at)

        rate_card = cls(
            id=id,
            object_=object_,
            organization_id=organization_id,
            name=name,
            vehicle_type=vehicle_type,
            status=status,
            version=version,
            version_id=version_id,
            rules=rules,
            vat_registered=vat_registered,
            created_at=created_at,
            updated_at=updated_at,
            notes=notes,
            version_created_by=version_created_by,
            version_created_at=version_created_at,
        )

        rate_card.additional_properties = d
        return rate_card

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
