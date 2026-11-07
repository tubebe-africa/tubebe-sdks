# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.trade_address_resolution_function import (
    TradeAddressResolutionFunction,
    check_trade_address_resolution_function,
)
from ..models.trade_address_resolution_kind import (
    TradeAddressResolutionKind,
    check_trade_address_resolution_kind,
)
from ..models.trade_address_resolution_status import (
    TradeAddressResolutionStatus,
    check_trade_address_resolution_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="TradeAddressResolution")


@_attrs_define
class TradeAddressResolution:
    """What a Trade Address resolves to, limited to what the owner consents to share with the caller."""

    address: str
    """ The resolved address in canonical lowercase form. """
    primary_address: str
    """ The organisation's primary Trade Address. Equals the organisation part of `address` unless the queried label
    is an alias (DS-101). """
    kind: TradeAddressResolutionKind
    organization_id: str
    status: TradeAddressResolutionStatus
    """ Aliases resolve as active; redirected is used only for renames and mergers (DS-101). """
    legal_name: str | Unset = UNSET
    location_id: str | Unset = UNSET
    function: TradeAddressResolutionFunction | Unset = UNSET
    """ For function addresses; where that document type is routed. """
    accepted_documents: list[str] | Unset = UNSET
    redirect_to: str | Unset = UNSET
    """ Present when status is redirected (rename or merger). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address

        primary_address = self.primary_address

        kind: str = self.kind

        organization_id = self.organization_id

        status: str = self.status

        legal_name = self.legal_name

        location_id = self.location_id

        function: str | Unset = UNSET
        if not isinstance(self.function, Unset):
            function = self.function

        accepted_documents: list[str] | Unset = UNSET
        if not isinstance(self.accepted_documents, Unset):
            accepted_documents = self.accepted_documents

        redirect_to = self.redirect_to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address": address,
                "primary_address": primary_address,
                "kind": kind,
                "organization_id": organization_id,
                "status": status,
            }
        )
        if legal_name is not UNSET:
            field_dict["legal_name"] = legal_name
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if function is not UNSET:
            field_dict["function"] = function
        if accepted_documents is not UNSET:
            field_dict["accepted_documents"] = accepted_documents
        if redirect_to is not UNSET:
            field_dict["redirect_to"] = redirect_to

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        address = d.pop("address")

        primary_address = d.pop("primary_address")

        kind = check_trade_address_resolution_kind(d.pop("kind"))

        organization_id = d.pop("organization_id")

        status = check_trade_address_resolution_status(d.pop("status"))

        legal_name = d.pop("legal_name", UNSET)

        location_id = d.pop("location_id", UNSET)

        _function = d.pop("function", UNSET)
        function: TradeAddressResolutionFunction | Unset
        if isinstance(_function, Unset):
            function = UNSET
        else:
            function = check_trade_address_resolution_function(_function)

        accepted_documents = cast(list[str], d.pop("accepted_documents", UNSET))

        redirect_to = d.pop("redirect_to", UNSET)

        trade_address_resolution = cls(
            address=address,
            primary_address=primary_address,
            kind=kind,
            organization_id=organization_id,
            status=status,
            legal_name=legal_name,
            location_id=location_id,
            function=function,
            accepted_documents=accepted_documents,
            redirect_to=redirect_to,
        )

        trade_address_resolution.additional_properties = d
        return trade_address_resolution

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
