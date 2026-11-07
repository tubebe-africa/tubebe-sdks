# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.temperature_profile_input_basis import (
    TemperatureProfileInputBasis,
    check_temperature_profile_input_basis,
)
from ..models.temperature_profile_input_status import (
    TemperatureProfileInputStatus,
    check_temperature_profile_input_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.consignment_party_input import ConsignmentPartyInput


T = TypeVar("T", bound="TemperatureProfileInput")


@_attrs_define
class TemperatureProfileInput:
    """Create (from template_key, or name, min_celsius and max_celsius) or change."""

    name: str | Unset = UNSET
    min_celsius: float | str | Unset = UNSET
    """ A decimal number, as a string (preferred) or a JSON number (loggers often send numbers). """
    max_celsius: float | str | Unset = UNSET
    """ A decimal number, as a string (preferred) or a JSON number (loggers often send numbers). """
    max_excursion_minutes: int | Unset = UNSET
    mkt_applies: bool | Unset = UNSET
    product_ids: list[str] | Unset = UNSET
    status: TemperatureProfileInputStatus | Unset = UNSET
    basis: TemperatureProfileInputBasis | Unset = UNSET
    template_key: str | Unset = UNSET
    buyer: ConsignmentPartyInput | Unset = UNSET
    specification_reference: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        min_celsius: float | str | Unset
        if isinstance(self.min_celsius, Unset):
            min_celsius = UNSET
        else:
            min_celsius = self.min_celsius

        max_celsius: float | str | Unset
        if isinstance(self.max_celsius, Unset):
            max_celsius = UNSET
        else:
            max_celsius = self.max_celsius

        max_excursion_minutes = self.max_excursion_minutes

        mkt_applies = self.mkt_applies

        product_ids: list[str] | Unset = UNSET
        if not isinstance(self.product_ids, Unset):
            product_ids = self.product_ids

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        basis: str | Unset = UNSET
        if not isinstance(self.basis, Unset):
            basis = self.basis

        template_key = self.template_key

        buyer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.buyer, Unset):
            buyer = self.buyer.to_dict()

        specification_reference = self.specification_reference

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if min_celsius is not UNSET:
            field_dict["min_celsius"] = min_celsius
        if max_celsius is not UNSET:
            field_dict["max_celsius"] = max_celsius
        if max_excursion_minutes is not UNSET:
            field_dict["max_excursion_minutes"] = max_excursion_minutes
        if mkt_applies is not UNSET:
            field_dict["mkt_applies"] = mkt_applies
        if product_ids is not UNSET:
            field_dict["product_ids"] = product_ids
        if status is not UNSET:
            field_dict["status"] = status
        if basis is not UNSET:
            field_dict["basis"] = basis
        if template_key is not UNSET:
            field_dict["template_key"] = template_key
        if buyer is not UNSET:
            field_dict["buyer"] = buyer
        if specification_reference is not UNSET:
            field_dict["specification_reference"] = specification_reference

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.consignment_party_input import (
            ConsignmentPartyInput,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        def _parse_min_celsius(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        min_celsius = _parse_min_celsius(d.pop("min_celsius", UNSET))

        def _parse_max_celsius(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        max_celsius = _parse_max_celsius(d.pop("max_celsius", UNSET))

        max_excursion_minutes = d.pop("max_excursion_minutes", UNSET)

        mkt_applies = d.pop("mkt_applies", UNSET)

        product_ids = cast(list[str], d.pop("product_ids", UNSET))

        _status = d.pop("status", UNSET)
        status: TemperatureProfileInputStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_temperature_profile_input_status(_status)

        _basis = d.pop("basis", UNSET)
        basis: TemperatureProfileInputBasis | Unset
        if isinstance(_basis, Unset):
            basis = UNSET
        else:
            basis = check_temperature_profile_input_basis(_basis)

        template_key = d.pop("template_key", UNSET)

        _buyer = d.pop("buyer", UNSET)
        buyer: ConsignmentPartyInput | Unset
        if isinstance(_buyer, Unset):
            buyer = UNSET
        else:
            buyer = ConsignmentPartyInput.from_dict(_buyer)

        specification_reference = d.pop("specification_reference", UNSET)

        temperature_profile_input = cls(
            name=name,
            min_celsius=min_celsius,
            max_celsius=max_celsius,
            max_excursion_minutes=max_excursion_minutes,
            mkt_applies=mkt_applies,
            product_ids=product_ids,
            status=status,
            basis=basis,
            template_key=template_key,
            buyer=buyer,
            specification_reference=specification_reference,
        )

        return temperature_profile_input
