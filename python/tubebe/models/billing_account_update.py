# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.funding_method import FundingMethod, check_funding_method
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contact_ref import ContactRef
    from ..models.money import Money


T = TypeVar("T", bound="BillingAccountUpdate")


@_attrs_define
class BillingAccountUpdate:
    """Any of the three; at least one. A field you leave out keeps its value."""

    preferred_methods: list[FundingMethod] | Unset = UNSET
    threshold: Money | None | Unset = UNSET
    """ Null removes it (with threshold_auto_collect). """
    billing_contacts: list[ContactRef] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.money import Money

        preferred_methods: list[str] | Unset = UNSET
        if not isinstance(self.preferred_methods, Unset):
            preferred_methods = []
            for preferred_methods_item_data in self.preferred_methods:
                preferred_methods_item: str = preferred_methods_item_data
                preferred_methods.append(preferred_methods_item)

        threshold: dict[str, Any] | None | Unset
        if isinstance(self.threshold, Unset):
            threshold = UNSET
        elif isinstance(self.threshold, Money):
            threshold = self.threshold.to_dict()
        else:
            threshold = self.threshold

        billing_contacts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.billing_contacts, Unset):
            billing_contacts = []
            for billing_contacts_item_data in self.billing_contacts:
                billing_contacts_item = billing_contacts_item_data.to_dict()
                billing_contacts.append(billing_contacts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if preferred_methods is not UNSET:
            field_dict["preferred_methods"] = preferred_methods
        if threshold is not UNSET:
            field_dict["threshold"] = threshold
        if billing_contacts is not UNSET:
            field_dict["billing_contacts"] = billing_contacts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.contact_ref import ContactRef
        from ..models.money import Money

        d = dict(src_dict)
        _preferred_methods = d.pop("preferred_methods", UNSET)
        preferred_methods: list[FundingMethod] | Unset = UNSET
        if _preferred_methods is not UNSET:
            preferred_methods = []
            for preferred_methods_item_data in _preferred_methods:
                preferred_methods_item = check_funding_method(
                    preferred_methods_item_data
                )

                preferred_methods.append(preferred_methods_item)

        def _parse_threshold(data: object) -> Money | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                threshold_type_0 = Money.from_dict(data)

                return threshold_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None | Unset, data)

        threshold = _parse_threshold(d.pop("threshold", UNSET))

        _billing_contacts = d.pop("billing_contacts", UNSET)
        billing_contacts: list[ContactRef] | Unset = UNSET
        if _billing_contacts is not UNSET:
            billing_contacts = []
            for billing_contacts_item_data in _billing_contacts:
                billing_contacts_item = ContactRef.from_dict(billing_contacts_item_data)

                billing_contacts.append(billing_contacts_item)

        billing_account_update = cls(
            preferred_methods=preferred_methods,
            threshold=threshold,
            billing_contacts=billing_contacts,
        )

        billing_account_update.additional_properties = d
        return billing_account_update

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
