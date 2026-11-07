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

from ..models.payment_destination_purposes_item import (
    PaymentDestinationPurposesItem,
    check_payment_destination_purposes_item,
)
from ..models.payment_destination_scheme import (
    PaymentDestinationScheme,
    check_payment_destination_scheme,
)
from ..models.payment_destination_status import (
    PaymentDestinationStatus,
    check_payment_destination_status,
)

if TYPE_CHECKING:
    from ..models.payment_destination_version import PaymentDestinationVersion


T = TypeVar("T", bound="PaymentDestination")


@_attrs_define
class PaymentDestination:
    id: str
    object_: Literal["payment_destination"]
    organization_id: str
    scheme: PaymentDestinationScheme
    purposes: list[PaymentDestinationPurposesItem]
    """ receive_payments - merchant-direct; receive_payouts - controlled-collection remittances and refunds (later
    slices). """
    status: PaymentDestinationStatus
    current_version: PaymentDestinationVersion
    """ One immutable version of a destination. It receives payments or payouts only once verified (ownership
    evidence checked and decided by two Tubebe operators), confirmed out of band through a contact on file before
    the request, and past its cooling-off (ADR-RAIL-07). """
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        organization_id = self.organization_id

        scheme: str = self.scheme

        purposes = []
        for purposes_item_data in self.purposes:
            purposes_item: str = purposes_item_data
            purposes.append(purposes_item)

        status: str = self.status

        current_version = self.current_version.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "organization_id": organization_id,
                "scheme": scheme,
                "purposes": purposes,
                "status": status,
                "current_version": current_version,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.payment_destination_version import (
            PaymentDestinationVersion,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["payment_destination"], d.pop("object"))
        if object_ != "payment_destination":
            raise ValueError(
                f"object must match const 'payment_destination', got '{object_}'"
            )

        organization_id = d.pop("organization_id")

        scheme = check_payment_destination_scheme(d.pop("scheme"))

        purposes = []
        _purposes = d.pop("purposes")
        for purposes_item_data in _purposes:
            purposes_item = check_payment_destination_purposes_item(purposes_item_data)

            purposes.append(purposes_item)

        status = check_payment_destination_status(d.pop("status"))

        current_version = PaymentDestinationVersion.from_dict(d.pop("current_version"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        payment_destination = cls(
            id=id,
            object_=object_,
            organization_id=organization_id,
            scheme=scheme,
            purposes=purposes,
            status=status,
            current_version=current_version,
            created_at=created_at,
            updated_at=updated_at,
        )

        payment_destination.additional_properties = d
        return payment_destination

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
