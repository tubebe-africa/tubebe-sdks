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

from ..models.organization_access_tier import (
    OrganizationAccessTier,
    check_organization_access_tier,
)
from ..models.organization_verification_status import (
    OrganizationVerificationStatus,
    check_organization_verification_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.organization_contact import OrganizationContact
    from ..models.organization_endpoints_item import OrganizationEndpointsItem
    from ..models.postal_address import PostalAddress


T = TypeVar("T", bound="Organization")


@_attrs_define
class Organization:
    id: str
    object_: Literal["organization"]
    legal_name: str
    country: str
    access_tier: OrganizationAccessTier
    """ Network access tier (Network Framework, "Access Tiers"). """
    verification_status: OrganizationVerificationStatus
    created_at: datetime.datetime
    trading_name: str | Unset = UNSET
    kra_pin: str | Unset = UNSET
    """ Kenya Revenue Authority PIN (verified through KYB). """
    registration_number: str | Unset = UNSET
    gln: str | Unset = UNSET
    """ GS1 Global Location Number of the legal entity. """
    vat_registered: bool | Unset = UNSET
    """ Registered for VAT with KRA (set from KYB; shown in the directory). """
    registered_address: PostalAddress | Unset = UNSET
    contact: OrganizationContact | Unset = UNSET
    """ Where invoices and network notices reach the organisation. Own organisation only. """
    gs1_company_prefix: str | Unset = UNSET
    """ GS1 Company Prefix licensed to the organisation. Own organisation only. """
    trade_addresses: list[str] | Unset = UNSET
    endpoints: list[OrganizationEndpointsItem] | Unset = UNSET
    """ Electronic addresses for document exchange (G15; UBL EndpointID BT-34/49): the Tubebe ID, the GLN (ISO 6523
    scheme 0088) when visible to you, and the Trade Addresses. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        legal_name = self.legal_name

        country = self.country

        access_tier: str = self.access_tier

        verification_status: str = self.verification_status

        created_at = self.created_at.isoformat()

        trading_name = self.trading_name

        kra_pin = self.kra_pin

        registration_number = self.registration_number

        gln = self.gln

        vat_registered = self.vat_registered

        registered_address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.registered_address, Unset):
            registered_address = self.registered_address.to_dict()

        contact: dict[str, Any] | Unset = UNSET
        if not isinstance(self.contact, Unset):
            contact = self.contact.to_dict()

        gs1_company_prefix = self.gs1_company_prefix

        trade_addresses: list[str] | Unset = UNSET
        if not isinstance(self.trade_addresses, Unset):
            trade_addresses = self.trade_addresses

        endpoints: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.endpoints, Unset):
            endpoints = []
            for endpoints_item_data in self.endpoints:
                endpoints_item = endpoints_item_data.to_dict()
                endpoints.append(endpoints_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "legal_name": legal_name,
                "country": country,
                "access_tier": access_tier,
                "verification_status": verification_status,
                "created_at": created_at,
            }
        )
        if trading_name is not UNSET:
            field_dict["trading_name"] = trading_name
        if kra_pin is not UNSET:
            field_dict["kra_pin"] = kra_pin
        if registration_number is not UNSET:
            field_dict["registration_number"] = registration_number
        if gln is not UNSET:
            field_dict["gln"] = gln
        if vat_registered is not UNSET:
            field_dict["vat_registered"] = vat_registered
        if registered_address is not UNSET:
            field_dict["registered_address"] = registered_address
        if contact is not UNSET:
            field_dict["contact"] = contact
        if gs1_company_prefix is not UNSET:
            field_dict["gs1_company_prefix"] = gs1_company_prefix
        if trade_addresses is not UNSET:
            field_dict["trade_addresses"] = trade_addresses
        if endpoints is not UNSET:
            field_dict["endpoints"] = endpoints

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.organization_contact import OrganizationContact
        from ..models.organization_endpoints_item import (
            OrganizationEndpointsItem,
        )
        from ..models.postal_address import PostalAddress

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["organization"], d.pop("object"))
        if object_ != "organization":
            raise ValueError(f"object must match const 'organization', got '{object_}'")

        legal_name = d.pop("legal_name")

        country = d.pop("country")

        access_tier = check_organization_access_tier(d.pop("access_tier"))

        verification_status = check_organization_verification_status(
            d.pop("verification_status")
        )

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        trading_name = d.pop("trading_name", UNSET)

        kra_pin = d.pop("kra_pin", UNSET)

        registration_number = d.pop("registration_number", UNSET)

        gln = d.pop("gln", UNSET)

        vat_registered = d.pop("vat_registered", UNSET)

        _registered_address = d.pop("registered_address", UNSET)
        registered_address: PostalAddress | Unset
        if isinstance(_registered_address, Unset):
            registered_address = UNSET
        else:
            registered_address = PostalAddress.from_dict(_registered_address)

        _contact = d.pop("contact", UNSET)
        contact: OrganizationContact | Unset
        if isinstance(_contact, Unset):
            contact = UNSET
        else:
            contact = OrganizationContact.from_dict(_contact)

        gs1_company_prefix = d.pop("gs1_company_prefix", UNSET)

        trade_addresses = cast(list[str], d.pop("trade_addresses", UNSET))

        _endpoints = d.pop("endpoints", UNSET)
        endpoints: list[OrganizationEndpointsItem] | Unset = UNSET
        if _endpoints is not UNSET:
            endpoints = []
            for endpoints_item_data in _endpoints:
                endpoints_item = OrganizationEndpointsItem.from_dict(
                    endpoints_item_data
                )

                endpoints.append(endpoints_item)

        organization = cls(
            id=id,
            object_=object_,
            legal_name=legal_name,
            country=country,
            access_tier=access_tier,
            verification_status=verification_status,
            created_at=created_at,
            trading_name=trading_name,
            kra_pin=kra_pin,
            registration_number=registration_number,
            gln=gln,
            vat_registered=vat_registered,
            registered_address=registered_address,
            contact=contact,
            gs1_company_prefix=gs1_company_prefix,
            trade_addresses=trade_addresses,
            endpoints=endpoints,
        )

        organization.additional_properties = d
        return organization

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
