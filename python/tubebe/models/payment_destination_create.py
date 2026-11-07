# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.payment_destination_create_purposes_item import (
    PaymentDestinationCreatePurposesItem,
    check_payment_destination_create_purposes_item,
)
from ..models.payment_destination_create_scheme import (
    PaymentDestinationCreateScheme,
    check_payment_destination_create_scheme,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.destination_identifiers import DestinationIdentifiers


T = TypeVar("T", bound="PaymentDestinationCreate")


@_attrs_define
class PaymentDestinationCreate:
    scheme: PaymentDestinationCreateScheme
    """ A new version keeps the destination's scheme. """
    identifiers: DestinationIdentifiers
    """ Per scheme: mpesa_paybill business_short_code (and optionally account_reference); mpesa_till till_number;
    bank_account bank_code and account_number; mpesa_phone mpesa_phone. Nothing else. """
    display_name: str
    purposes: list[PaymentDestinationCreatePurposesItem]
    ownership_evidence_file_ids: list[str] | Unset = UNSET
    """ Bank letter or statement header (POST /files). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        scheme: str = self.scheme

        identifiers = self.identifiers.to_dict()

        display_name = self.display_name

        purposes = []
        for purposes_item_data in self.purposes:
            purposes_item: str = purposes_item_data
            purposes.append(purposes_item)

        ownership_evidence_file_ids: list[str] | Unset = UNSET
        if not isinstance(self.ownership_evidence_file_ids, Unset):
            ownership_evidence_file_ids = self.ownership_evidence_file_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scheme": scheme,
                "identifiers": identifiers,
                "display_name": display_name,
                "purposes": purposes,
            }
        )
        if ownership_evidence_file_ids is not UNSET:
            field_dict["ownership_evidence_file_ids"] = ownership_evidence_file_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.destination_identifiers import (
            DestinationIdentifiers,
        )

        d = dict(src_dict)
        scheme = check_payment_destination_create_scheme(d.pop("scheme"))

        identifiers = DestinationIdentifiers.from_dict(d.pop("identifiers"))

        display_name = d.pop("display_name")

        purposes = []
        _purposes = d.pop("purposes")
        for purposes_item_data in _purposes:
            purposes_item = check_payment_destination_create_purposes_item(
                purposes_item_data
            )

            purposes.append(purposes_item)

        ownership_evidence_file_ids = cast(
            list[str], d.pop("ownership_evidence_file_ids", UNSET)
        )

        payment_destination_create = cls(
            scheme=scheme,
            identifiers=identifiers,
            display_name=display_name,
            purposes=purposes,
            ownership_evidence_file_ids=ownership_evidence_file_ids,
        )

        payment_destination_create.additional_properties = d
        return payment_destination_create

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
