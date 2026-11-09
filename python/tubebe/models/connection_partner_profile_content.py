# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connection_partner_profile_content_code_lists import (
        ConnectionPartnerProfileContentCodeLists,
    )
    from ..models.connection_partner_profile_content_control_numbers import (
        ConnectionPartnerProfileContentControlNumbers,
    )
    from ..models.connection_partner_profile_content_formats import (
        ConnectionPartnerProfileContentFormats,
    )
    from ..models.connection_partner_profile_content_header_codes import (
        ConnectionPartnerProfileContentHeaderCodes,
    )
    from ..models.connection_partner_profile_content_reason_codes import (
        ConnectionPartnerProfileContentReasonCodes,
    )
    from ..models.connection_partner_profile_content_splitting import (
        ConnectionPartnerProfileContentSplitting,
    )
    from ..models.connection_partner_profile_content_unit_codes import (
        ConnectionPartnerProfileContentUnitCodes,
    )
    from ..models.connection_partner_reference import ConnectionPartnerReference


T = TypeVar("T", bound="ConnectionPartnerProfileContent")


@_attrs_define
class ConnectionPartnerProfileContent:
    """What one trading relationship needs beyond the mapping template, so the template stays the same for every partner:
    code-list overrides, the partner's own numbers for parties, locations and products, unit and reason codes, header
    code variants, splitting, formats and control-number sequences. The connector applies it; Tubebe never resolves a
    party, location or product through the partner's numbers.

    """

    code_lists: ConnectionPartnerProfileContentCodeLists | Unset = UNSET
    """ Template ID (system/object/direction, every version) to code list to code to the partner's code. Only a
    template's overridable lists can be overridden: for a template of Tubebe's own library a list it does not have,
    or does not let a profile override, is refused (422). """
    unit_codes: ConnectionPartnerProfileContentUnitCodes | Unset = UNSET
    """ UN/ECE Rec 20 units to the partner's units (the overridable code list unit of a template). """
    reason_codes: ConnectionPartnerProfileContentReasonCodes | Unset = UNSET
    """ Tubebe's reasons (a line accepted short, a received line refused) to the partner's codes (the overridable
    code list reason). """
    header_codes: ConnectionPartnerProfileContentHeaderCodes | Unset = UNSET
    """ The header code variants the partner's guide requires: code list name to Tubebe's value to the partner's.
    """
    parties: list[ConnectionPartnerReference] | Unset = UNSET
    """ The partner's vendor or customer numbers (at most 5000); tubebe_id is an organisation ID. """
    locations: list[ConnectionPartnerReference] | Unset = UNSET
    """ The partner's ship-to or site codes (at most 5000); tubebe_id is a location ID. """
    products: list[ConnectionPartnerReference] | Unset = UNSET
    """ The partner's item numbers (at most 5000); tubebe_id is a product ID. """
    splitting: ConnectionPartnerProfileContentSplitting | Unset = UNSET
    formats: ConnectionPartnerProfileContentFormats | Unset = UNSET
    control_numbers: ConnectionPartnerProfileContentControlNumbers | Unset = UNSET
    """ The sequences the partner expects, by kind (interchange, group, transaction, or the partner's own lower-case
    kind). """

    def to_dict(self) -> dict[str, Any]:
        code_lists: dict[str, Any] | Unset = UNSET
        if not isinstance(self.code_lists, Unset):
            code_lists = self.code_lists.to_dict()

        unit_codes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.unit_codes, Unset):
            unit_codes = self.unit_codes.to_dict()

        reason_codes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason_codes, Unset):
            reason_codes = self.reason_codes.to_dict()

        header_codes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.header_codes, Unset):
            header_codes = self.header_codes.to_dict()

        parties: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.parties, Unset):
            parties = []
            for parties_item_data in self.parties:
                parties_item = parties_item_data.to_dict()
                parties.append(parties_item)

        locations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.locations, Unset):
            locations = []
            for locations_item_data in self.locations:
                locations_item = locations_item_data.to_dict()
                locations.append(locations_item)

        products: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.products, Unset):
            products = []
            for products_item_data in self.products:
                products_item = products_item_data.to_dict()
                products.append(products_item)

        splitting: dict[str, Any] | Unset = UNSET
        if not isinstance(self.splitting, Unset):
            splitting = self.splitting.to_dict()

        formats: dict[str, Any] | Unset = UNSET
        if not isinstance(self.formats, Unset):
            formats = self.formats.to_dict()

        control_numbers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.control_numbers, Unset):
            control_numbers = self.control_numbers.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if code_lists is not UNSET:
            field_dict["code_lists"] = code_lists
        if unit_codes is not UNSET:
            field_dict["unit_codes"] = unit_codes
        if reason_codes is not UNSET:
            field_dict["reason_codes"] = reason_codes
        if header_codes is not UNSET:
            field_dict["header_codes"] = header_codes
        if parties is not UNSET:
            field_dict["parties"] = parties
        if locations is not UNSET:
            field_dict["locations"] = locations
        if products is not UNSET:
            field_dict["products"] = products
        if splitting is not UNSET:
            field_dict["splitting"] = splitting
        if formats is not UNSET:
            field_dict["formats"] = formats
        if control_numbers is not UNSET:
            field_dict["control_numbers"] = control_numbers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_partner_profile_content_code_lists import (
            ConnectionPartnerProfileContentCodeLists,
        )
        from ..models.connection_partner_profile_content_control_numbers import (
            ConnectionPartnerProfileContentControlNumbers,
        )
        from ..models.connection_partner_profile_content_formats import (
            ConnectionPartnerProfileContentFormats,
        )
        from ..models.connection_partner_profile_content_header_codes import (
            ConnectionPartnerProfileContentHeaderCodes,
        )
        from ..models.connection_partner_profile_content_reason_codes import (
            ConnectionPartnerProfileContentReasonCodes,
        )
        from ..models.connection_partner_profile_content_splitting import (
            ConnectionPartnerProfileContentSplitting,
        )
        from ..models.connection_partner_profile_content_unit_codes import (
            ConnectionPartnerProfileContentUnitCodes,
        )
        from ..models.connection_partner_reference import (
            ConnectionPartnerReference,
        )

        d = dict(src_dict)
        _code_lists = d.pop("code_lists", UNSET)
        code_lists: ConnectionPartnerProfileContentCodeLists | Unset
        if isinstance(_code_lists, Unset):
            code_lists = UNSET
        else:
            code_lists = ConnectionPartnerProfileContentCodeLists.from_dict(_code_lists)

        _unit_codes = d.pop("unit_codes", UNSET)
        unit_codes: ConnectionPartnerProfileContentUnitCodes | Unset
        if isinstance(_unit_codes, Unset):
            unit_codes = UNSET
        else:
            unit_codes = ConnectionPartnerProfileContentUnitCodes.from_dict(_unit_codes)

        _reason_codes = d.pop("reason_codes", UNSET)
        reason_codes: ConnectionPartnerProfileContentReasonCodes | Unset
        if isinstance(_reason_codes, Unset):
            reason_codes = UNSET
        else:
            reason_codes = ConnectionPartnerProfileContentReasonCodes.from_dict(
                _reason_codes
            )

        _header_codes = d.pop("header_codes", UNSET)
        header_codes: ConnectionPartnerProfileContentHeaderCodes | Unset
        if isinstance(_header_codes, Unset):
            header_codes = UNSET
        else:
            header_codes = ConnectionPartnerProfileContentHeaderCodes.from_dict(
                _header_codes
            )

        _parties = d.pop("parties", UNSET)
        parties: list[ConnectionPartnerReference] | Unset = UNSET
        if _parties is not UNSET:
            parties = []
            for parties_item_data in _parties:
                parties_item = ConnectionPartnerReference.from_dict(parties_item_data)

                parties.append(parties_item)

        _locations = d.pop("locations", UNSET)
        locations: list[ConnectionPartnerReference] | Unset = UNSET
        if _locations is not UNSET:
            locations = []
            for locations_item_data in _locations:
                locations_item = ConnectionPartnerReference.from_dict(
                    locations_item_data
                )

                locations.append(locations_item)

        _products = d.pop("products", UNSET)
        products: list[ConnectionPartnerReference] | Unset = UNSET
        if _products is not UNSET:
            products = []
            for products_item_data in _products:
                products_item = ConnectionPartnerReference.from_dict(products_item_data)

                products.append(products_item)

        _splitting = d.pop("splitting", UNSET)
        splitting: ConnectionPartnerProfileContentSplitting | Unset
        if isinstance(_splitting, Unset):
            splitting = UNSET
        else:
            splitting = ConnectionPartnerProfileContentSplitting.from_dict(_splitting)

        _formats = d.pop("formats", UNSET)
        formats: ConnectionPartnerProfileContentFormats | Unset
        if isinstance(_formats, Unset):
            formats = UNSET
        else:
            formats = ConnectionPartnerProfileContentFormats.from_dict(_formats)

        _control_numbers = d.pop("control_numbers", UNSET)
        control_numbers: ConnectionPartnerProfileContentControlNumbers | Unset
        if isinstance(_control_numbers, Unset):
            control_numbers = UNSET
        else:
            control_numbers = ConnectionPartnerProfileContentControlNumbers.from_dict(
                _control_numbers
            )

        connection_partner_profile_content = cls(
            code_lists=code_lists,
            unit_codes=unit_codes,
            reason_codes=reason_codes,
            header_codes=header_codes,
            parties=parties,
            locations=locations,
            products=products,
            splitting=splitting,
            formats=formats,
            control_numbers=control_numbers,
        )

        return connection_partner_profile_content
