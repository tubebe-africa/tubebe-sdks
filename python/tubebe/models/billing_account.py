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

from ..models.billing_account_billing_period import (
    BillingAccountBillingPeriod,
    check_billing_account_billing_period,
)
from ..models.funding_method import FundingMethod, check_funding_method

if TYPE_CHECKING:
    from ..models.contact_ref import ContactRef
    from ..models.credit_terms import CreditTerms
    from ..models.method_option import MethodOption
    from ..models.money import Money


T = TypeVar("T", bound="BillingAccount")


@_attrs_define
class BillingAccount:
    id: None | str
    """ Null until the account is first changed. """
    object_: Literal["billing_account"]
    organization_id: str
    version: int
    """ Every change is a new version (0: never changed, the defaults). The ETag is this version. """
    currency: Literal["KES"]
    billing_period: BillingAccountBillingPeriod
    """ Billing periods are calendar months in East Africa Time (DS-170). """
    preferred_methods: list[FundingMethod]
    """ Your order. Each new charge is funded by the first preferred method that is eligible at its milestone; it
    takes effect for new chargeable work only (R-F2). Defaults to postpaid_invoice (DS-017). """
    methods: list[MethodOption]
    """ Every funding method and whether you may choose it now. """
    current_method: FundingMethod
    """ How a fee is paid (ADR-REV-02): it selects the rate row in the approved price version. Clients must tolerate
    new values. """
    threshold: Money | None
    """ threshold_auto_collect only: accrued fees are invoiced early each time they reach it. At most the credit
    limit. """
    billing_contacts: list[ContactRef]
    credit_terms: CreditTerms | None
    """ Null when none are contracted: no postpaid or threshold billing. """
    effective_from: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.credit_terms import CreditTerms
        from ..models.money import Money

        id: None | str
        id = self.id

        object_ = self.object_

        organization_id = self.organization_id

        version = self.version

        currency = self.currency

        billing_period: str = self.billing_period

        preferred_methods = []
        for preferred_methods_item_data in self.preferred_methods:
            preferred_methods_item: str = preferred_methods_item_data
            preferred_methods.append(preferred_methods_item)

        methods = []
        for methods_item_data in self.methods:
            methods_item = methods_item_data.to_dict()
            methods.append(methods_item)

        current_method: str = self.current_method

        threshold: dict[str, Any] | None
        if isinstance(self.threshold, Money):
            threshold = self.threshold.to_dict()
        else:
            threshold = self.threshold

        billing_contacts = []
        for billing_contacts_item_data in self.billing_contacts:
            billing_contacts_item = billing_contacts_item_data.to_dict()
            billing_contacts.append(billing_contacts_item)

        credit_terms: dict[str, Any] | None
        if isinstance(self.credit_terms, CreditTerms):
            credit_terms = self.credit_terms.to_dict()
        else:
            credit_terms = self.credit_terms

        effective_from: None | str
        if isinstance(self.effective_from, datetime.datetime):
            effective_from = self.effective_from.isoformat()
        else:
            effective_from = self.effective_from

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "organization_id": organization_id,
                "version": version,
                "currency": currency,
                "billing_period": billing_period,
                "preferred_methods": preferred_methods,
                "methods": methods,
                "current_method": current_method,
                "threshold": threshold,
                "billing_contacts": billing_contacts,
                "credit_terms": credit_terms,
                "effective_from": effective_from,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.contact_ref import ContactRef
        from ..models.credit_terms import CreditTerms
        from ..models.method_option import MethodOption
        from ..models.money import Money

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        object_ = cast(Literal["billing_account"], d.pop("object"))
        if object_ != "billing_account":
            raise ValueError(
                f"object must match const 'billing_account', got '{object_}'"
            )

        organization_id = d.pop("organization_id")

        version = d.pop("version")

        currency = cast(Literal["KES"], d.pop("currency"))
        if currency != "KES":
            raise ValueError(f"currency must match const 'KES', got '{currency}'")

        billing_period = check_billing_account_billing_period(d.pop("billing_period"))

        preferred_methods = []
        _preferred_methods = d.pop("preferred_methods")
        for preferred_methods_item_data in _preferred_methods:
            preferred_methods_item = check_funding_method(preferred_methods_item_data)

            preferred_methods.append(preferred_methods_item)

        methods = []
        _methods = d.pop("methods")
        for methods_item_data in _methods:
            methods_item = MethodOption.from_dict(methods_item_data)

            methods.append(methods_item)

        current_method = check_funding_method(d.pop("current_method"))

        def _parse_threshold(data: object) -> Money | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                threshold_type_0 = Money.from_dict(data)

                return threshold_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Money | None, data)

        threshold = _parse_threshold(d.pop("threshold"))

        billing_contacts = []
        _billing_contacts = d.pop("billing_contacts")
        for billing_contacts_item_data in _billing_contacts:
            billing_contacts_item = ContactRef.from_dict(billing_contacts_item_data)

            billing_contacts.append(billing_contacts_item)

        def _parse_credit_terms(data: object) -> CreditTerms | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credit_terms_type_0 = CreditTerms.from_dict(data)

                return credit_terms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreditTerms | None, data)

        credit_terms = _parse_credit_terms(d.pop("credit_terms"))

        def _parse_effective_from(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effective_from_type_0 = datetime.datetime.fromisoformat(data)

                return effective_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        effective_from = _parse_effective_from(d.pop("effective_from"))

        billing_account = cls(
            id=id,
            object_=object_,
            organization_id=organization_id,
            version=version,
            currency=currency,
            billing_period=billing_period,
            preferred_methods=preferred_methods,
            methods=methods,
            current_method=current_method,
            threshold=threshold,
            billing_contacts=billing_contacts,
            credit_terms=credit_terms,
            effective_from=effective_from,
        )

        billing_account.additional_properties = d
        return billing_account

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
