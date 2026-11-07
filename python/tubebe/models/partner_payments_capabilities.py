# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.partner_payments_capabilities_payment_methods_item import (
    PartnerPaymentsCapabilitiesPaymentMethodsItem,
    check_partner_payments_capabilities_payment_methods_item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerPaymentsCapabilities")


@_attrs_define
class PartnerPaymentsCapabilities:
    """Licence evidence is never sent here; it is requested in secure diligence after review."""

    payment_methods: list[PartnerPaymentsCapabilitiesPaymentMethodsItem] | Unset = UNSET
    operating_countries: list[str] | Unset = UNSET
    regulated_entity: bool | Unset = UNSET
    licensing_jurisdictions: list[str] | Unset = UNSET
    settlement_reconciliation: bool | Unset = UNSET
    sandbox_api: bool | Unset = UNSET
    dispute_support: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        payment_methods: list[str] | Unset = UNSET
        if not isinstance(self.payment_methods, Unset):
            payment_methods = []
            for payment_methods_item_data in self.payment_methods:
                payment_methods_item: str = payment_methods_item_data
                payment_methods.append(payment_methods_item)

        operating_countries: list[str] | Unset = UNSET
        if not isinstance(self.operating_countries, Unset):
            operating_countries = self.operating_countries

        regulated_entity = self.regulated_entity

        licensing_jurisdictions: list[str] | Unset = UNSET
        if not isinstance(self.licensing_jurisdictions, Unset):
            licensing_jurisdictions = self.licensing_jurisdictions

        settlement_reconciliation = self.settlement_reconciliation

        sandbox_api = self.sandbox_api

        dispute_support = self.dispute_support

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if payment_methods is not UNSET:
            field_dict["payment_methods"] = payment_methods
        if operating_countries is not UNSET:
            field_dict["operating_countries"] = operating_countries
        if regulated_entity is not UNSET:
            field_dict["regulated_entity"] = regulated_entity
        if licensing_jurisdictions is not UNSET:
            field_dict["licensing_jurisdictions"] = licensing_jurisdictions
        if settlement_reconciliation is not UNSET:
            field_dict["settlement_reconciliation"] = settlement_reconciliation
        if sandbox_api is not UNSET:
            field_dict["sandbox_api"] = sandbox_api
        if dispute_support is not UNSET:
            field_dict["dispute_support"] = dispute_support

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _payment_methods = d.pop("payment_methods", UNSET)
        payment_methods: list[PartnerPaymentsCapabilitiesPaymentMethodsItem] | Unset = (
            UNSET
        )
        if _payment_methods is not UNSET:
            payment_methods = []
            for payment_methods_item_data in _payment_methods:
                payment_methods_item = (
                    check_partner_payments_capabilities_payment_methods_item(
                        payment_methods_item_data
                    )
                )

                payment_methods.append(payment_methods_item)

        operating_countries = cast(list[str], d.pop("operating_countries", UNSET))

        regulated_entity = d.pop("regulated_entity", UNSET)

        licensing_jurisdictions = cast(
            list[str], d.pop("licensing_jurisdictions", UNSET)
        )

        settlement_reconciliation = d.pop("settlement_reconciliation", UNSET)

        sandbox_api = d.pop("sandbox_api", UNSET)

        dispute_support = d.pop("dispute_support", UNSET)

        partner_payments_capabilities = cls(
            payment_methods=payment_methods,
            operating_countries=operating_countries,
            regulated_entity=regulated_entity,
            licensing_jurisdictions=licensing_jurisdictions,
            settlement_reconciliation=settlement_reconciliation,
            sandbox_api=sandbox_api,
            dispute_support=dispute_support,
        )

        return partner_payments_capabilities
