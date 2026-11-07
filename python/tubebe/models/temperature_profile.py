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

from ..models.temperature_profile_basis import (
    TemperatureProfileBasis,
    check_temperature_profile_basis,
)
from ..models.temperature_profile_status import (
    TemperatureProfileStatus,
    check_temperature_profile_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.consignment_party import ConsignmentParty


T = TypeVar("T", bound="TemperatureProfile")


@_attrs_define
class TemperatureProfile:
    """A temperature range for a consignment: the buyer's specification (named), an editable template with its source
    cited, or the exporter's own. The exporter picks one per consignment.

    """

    id: str
    object_: Literal["temperature_profile"]
    name: str
    min_celsius: str
    """ A decimal number as a string (never a float). Readings also accept a JSON number. """
    max_celsius: str
    """ A decimal number as a string (never a float). Readings also accept a JSON number. """
    max_excursion_minutes: int
    mkt_applies: bool
    status: TemperatureProfileStatus
    basis: TemperatureProfileBasis
    product_ids: list[str]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    template_key: None | str | Unset = UNSET
    source_citation: None | str | Unset = UNSET
    buyer: ConsignmentParty | None | Unset = UNSET
    specification_reference: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.consignment_party import ConsignmentParty

        id = self.id

        object_ = self.object_

        name = self.name

        min_celsius = self.min_celsius

        max_celsius = self.max_celsius

        max_excursion_minutes = self.max_excursion_minutes

        mkt_applies = self.mkt_applies

        status: str = self.status

        basis: str = self.basis

        product_ids = self.product_ids

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        template_key: None | str | Unset
        if isinstance(self.template_key, Unset):
            template_key = UNSET
        else:
            template_key = self.template_key

        source_citation: None | str | Unset
        if isinstance(self.source_citation, Unset):
            source_citation = UNSET
        else:
            source_citation = self.source_citation

        buyer: dict[str, Any] | None | Unset
        if isinstance(self.buyer, Unset):
            buyer = UNSET
        elif isinstance(self.buyer, ConsignmentParty):
            buyer = self.buyer.to_dict()
        else:
            buyer = self.buyer

        specification_reference: None | str | Unset
        if isinstance(self.specification_reference, Unset):
            specification_reference = UNSET
        else:
            specification_reference = self.specification_reference

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "name": name,
                "min_celsius": min_celsius,
                "max_celsius": max_celsius,
                "max_excursion_minutes": max_excursion_minutes,
                "mkt_applies": mkt_applies,
                "status": status,
                "basis": basis,
                "product_ids": product_ids,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if template_key is not UNSET:
            field_dict["template_key"] = template_key
        if source_citation is not UNSET:
            field_dict["source_citation"] = source_citation
        if buyer is not UNSET:
            field_dict["buyer"] = buyer
        if specification_reference is not UNSET:
            field_dict["specification_reference"] = specification_reference

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.consignment_party import ConsignmentParty

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["temperature_profile"], d.pop("object"))
        if object_ != "temperature_profile":
            raise ValueError(
                f"object must match const 'temperature_profile', got '{object_}'"
            )

        name = d.pop("name")

        min_celsius = d.pop("min_celsius")

        max_celsius = d.pop("max_celsius")

        max_excursion_minutes = d.pop("max_excursion_minutes")

        mkt_applies = d.pop("mkt_applies")

        status = check_temperature_profile_status(d.pop("status"))

        basis = check_temperature_profile_basis(d.pop("basis"))

        product_ids = cast(list[str], d.pop("product_ids"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_template_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        template_key = _parse_template_key(d.pop("template_key", UNSET))

        def _parse_source_citation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_citation = _parse_source_citation(d.pop("source_citation", UNSET))

        def _parse_buyer(data: object) -> ConsignmentParty | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                buyer_type_0 = ConsignmentParty.from_dict(data)

                return buyer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConsignmentParty | None | Unset, data)

        buyer = _parse_buyer(d.pop("buyer", UNSET))

        def _parse_specification_reference(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        specification_reference = _parse_specification_reference(
            d.pop("specification_reference", UNSET)
        )

        temperature_profile = cls(
            id=id,
            object_=object_,
            name=name,
            min_celsius=min_celsius,
            max_celsius=max_celsius,
            max_excursion_minutes=max_excursion_minutes,
            mkt_applies=mkt_applies,
            status=status,
            basis=basis,
            product_ids=product_ids,
            created_at=created_at,
            updated_at=updated_at,
            template_key=template_key,
            source_citation=source_citation,
            buyer=buyer,
            specification_reference=specification_reference,
        )

        temperature_profile.additional_properties = d
        return temperature_profile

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
