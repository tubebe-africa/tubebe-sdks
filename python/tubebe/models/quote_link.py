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

from ..models.quote_link_funding_method import (
    QuoteLinkFundingMethod,
    check_quote_link_funding_method,
)
from ..models.quote_link_plan import QuoteLinkPlan, check_quote_link_plan
from ..models.quote_link_status import QuoteLinkStatus, check_quote_link_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.quote_link_accepted_type_0 import QuoteLinkAcceptedType0
    from ..models.quote_link_api_access import QuoteLinkAPIAccess
    from ..models.quote_link_declined_type_0 import QuoteLinkDeclinedType0
    from ..models.quote_link_line import QuoteLinkLine
    from ..models.quote_link_month import QuoteLinkMonth
    from ..models.quote_link_organization import QuoteLinkOrganization
    from ..models.quote_link_separately_priced_item import QuoteLinkSeparatelyPricedItem


T = TypeVar("T", bound="QuoteLink")


@_attrs_define
class QuoteLink:
    object_: Literal["quote_link"]
    quote_id: str
    reference: str
    """ The Join request's reference (njr_), as in the e-mails. """
    role: str
    """ The role the quote prices. """
    plan: QuoteLinkPlan
    funding_method: QuoteLinkFundingMethod
    """ How it is paid: a monthly invoice, or prepaid credits. """
    status: QuoteLinkStatus
    """ sent: awaiting an answer; accepted; declined; expired: past valid_until unanswered. """
    valid_until: datetime.datetime
    """ The deadline to accept. """
    sent_at: datetime.datetime
    typical: QuoteLinkMonth
    busiest: QuoteLinkMonth
    options: list[QuoteLinkLine]
    """ Features answered "maybe", priced apart; not in the totals. """
    separately_priced: list[QuoteLinkSeparatelyPricedItem]
    """ What is priced on the order form (messaging, trade documents, implementation and the like), with its price
    text. """
    accepted: None | QuoteLinkAcceptedType0
    """ null until accepted. """
    declined: None | QuoteLinkDeclinedType0
    """ null until declined. """
    terms_version: str
    """ The terms an acceptance names (POST /quote/acceptance). """
    vat_registered: bool
    """ Whether Tubebe is registered for VAT now. false: no VAT is charged on these amounts; true: they are before
    VAT, which the invoice adds. """
    api_access_requested: bool
    """ The request for information asked to connect your own software (API): yes or maybe. Then api_access says
    what it includes. """
    organization: QuoteLinkOrganization
    prepaid_not_available: bool | Unset = UNSET
    """ You asked to pay in advance (prepaid credits), which is not available yet: this quote is on a monthly
    invoice. """
    catalogue: str | Unset = UNSET
    """ The catalogue the plan's contents come from. """
    priced_at: datetime.datetime | Unset = UNSET
    api_access: QuoteLinkAPIAccess | Unset = UNSET
    contact_name: None | str | Unset = UNSET
    """ The contact the quote was sent to; shown to them and recorded with the acceptance. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.quote_link_accepted_type_0 import (
            QuoteLinkAcceptedType0,
        )
        from ..models.quote_link_declined_type_0 import (
            QuoteLinkDeclinedType0,
        )

        object_ = self.object_

        quote_id = self.quote_id

        reference = self.reference

        role = self.role

        plan: str = self.plan

        funding_method: str = self.funding_method

        status: str = self.status

        valid_until = self.valid_until.isoformat()

        sent_at = self.sent_at.isoformat()

        typical = self.typical.to_dict()

        busiest = self.busiest.to_dict()

        options = []
        for options_item_data in self.options:
            options_item = options_item_data.to_dict()
            options.append(options_item)

        separately_priced = []
        for separately_priced_item_data in self.separately_priced:
            separately_priced_item = separately_priced_item_data.to_dict()
            separately_priced.append(separately_priced_item)

        accepted: dict[str, Any] | None
        if isinstance(self.accepted, QuoteLinkAcceptedType0):
            accepted = self.accepted.to_dict()
        else:
            accepted = self.accepted

        declined: dict[str, Any] | None
        if isinstance(self.declined, QuoteLinkDeclinedType0):
            declined = self.declined.to_dict()
        else:
            declined = self.declined

        terms_version = self.terms_version

        vat_registered = self.vat_registered

        api_access_requested = self.api_access_requested

        organization = self.organization.to_dict()

        prepaid_not_available = self.prepaid_not_available

        catalogue = self.catalogue

        priced_at: str | Unset = UNSET
        if not isinstance(self.priced_at, Unset):
            priced_at = self.priced_at.isoformat()

        api_access: dict[str, Any] | Unset = UNSET
        if not isinstance(self.api_access, Unset):
            api_access = self.api_access.to_dict()

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "quote_id": quote_id,
                "reference": reference,
                "role": role,
                "plan": plan,
                "funding_method": funding_method,
                "status": status,
                "valid_until": valid_until,
                "sent_at": sent_at,
                "typical": typical,
                "busiest": busiest,
                "options": options,
                "separately_priced": separately_priced,
                "accepted": accepted,
                "declined": declined,
                "terms_version": terms_version,
                "vat_registered": vat_registered,
                "api_access_requested": api_access_requested,
                "organization": organization,
            }
        )
        if prepaid_not_available is not UNSET:
            field_dict["prepaid_not_available"] = prepaid_not_available
        if catalogue is not UNSET:
            field_dict["catalogue"] = catalogue
        if priced_at is not UNSET:
            field_dict["priced_at"] = priced_at
        if api_access is not UNSET:
            field_dict["api_access"] = api_access
        if contact_name is not UNSET:
            field_dict["contact_name"] = contact_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quote_link_accepted_type_0 import (
            QuoteLinkAcceptedType0,
        )
        from ..models.quote_link_api_access import QuoteLinkAPIAccess
        from ..models.quote_link_declined_type_0 import (
            QuoteLinkDeclinedType0,
        )
        from ..models.quote_link_line import QuoteLinkLine
        from ..models.quote_link_month import QuoteLinkMonth
        from ..models.quote_link_organization import (
            QuoteLinkOrganization,
        )
        from ..models.quote_link_separately_priced_item import (
            QuoteLinkSeparatelyPricedItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["quote_link"], d.pop("object"))
        if object_ != "quote_link":
            raise ValueError(f"object must match const 'quote_link', got '{object_}'")

        quote_id = d.pop("quote_id")

        reference = d.pop("reference")

        role = d.pop("role")

        plan = check_quote_link_plan(d.pop("plan"))

        funding_method = check_quote_link_funding_method(d.pop("funding_method"))

        status = check_quote_link_status(d.pop("status"))

        valid_until = datetime.datetime.fromisoformat(d.pop("valid_until"))

        sent_at = datetime.datetime.fromisoformat(d.pop("sent_at"))

        typical = QuoteLinkMonth.from_dict(d.pop("typical"))

        busiest = QuoteLinkMonth.from_dict(d.pop("busiest"))

        options = []
        _options = d.pop("options")
        for options_item_data in _options:
            options_item = QuoteLinkLine.from_dict(options_item_data)

            options.append(options_item)

        separately_priced = []
        _separately_priced = d.pop("separately_priced")
        for separately_priced_item_data in _separately_priced:
            separately_priced_item = QuoteLinkSeparatelyPricedItem.from_dict(
                separately_priced_item_data
            )

            separately_priced.append(separately_priced_item)

        def _parse_accepted(data: object) -> None | QuoteLinkAcceptedType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                accepted_type_0 = QuoteLinkAcceptedType0.from_dict(data)

                return accepted_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | QuoteLinkAcceptedType0, data)

        accepted = _parse_accepted(d.pop("accepted"))

        def _parse_declined(data: object) -> None | QuoteLinkDeclinedType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                declined_type_0 = QuoteLinkDeclinedType0.from_dict(data)

                return declined_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | QuoteLinkDeclinedType0, data)

        declined = _parse_declined(d.pop("declined"))

        terms_version = d.pop("terms_version")

        vat_registered = d.pop("vat_registered")

        api_access_requested = d.pop("api_access_requested")

        organization = QuoteLinkOrganization.from_dict(d.pop("organization"))

        prepaid_not_available = d.pop("prepaid_not_available", UNSET)

        catalogue = d.pop("catalogue", UNSET)

        _priced_at = d.pop("priced_at", UNSET)
        priced_at: datetime.datetime | Unset
        if isinstance(_priced_at, Unset):
            priced_at = UNSET
        else:
            priced_at = datetime.datetime.fromisoformat(_priced_at)

        _api_access = d.pop("api_access", UNSET)
        api_access: QuoteLinkAPIAccess | Unset
        if isinstance(_api_access, Unset):
            api_access = UNSET
        else:
            api_access = QuoteLinkAPIAccess.from_dict(_api_access)

        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contact_name", UNSET))

        quote_link = cls(
            object_=object_,
            quote_id=quote_id,
            reference=reference,
            role=role,
            plan=plan,
            funding_method=funding_method,
            status=status,
            valid_until=valid_until,
            sent_at=sent_at,
            typical=typical,
            busiest=busiest,
            options=options,
            separately_priced=separately_priced,
            accepted=accepted,
            declined=declined,
            terms_version=terms_version,
            vat_registered=vat_registered,
            api_access_requested=api_access_requested,
            organization=organization,
            prepaid_not_available=prepaid_not_available,
            catalogue=catalogue,
            priced_at=priced_at,
            api_access=api_access,
            contact_name=contact_name,
        )

        quote_link.additional_properties = d
        return quote_link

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
