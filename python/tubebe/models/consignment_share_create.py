# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.consignment_share_create_position_precision import (
    ConsignmentShareCreatePositionPrecision,
    check_consignment_share_create_position_precision,
)
from ..models.share_package import SharePackage, check_share_package
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.consignment_share_create_recipient import (
        ConsignmentShareCreateRecipient,
    )


T = TypeVar("T", bound="ConsignmentShareCreate")


@_attrs_define
class ConsignmentShareCreate:
    recipient: ConsignmentShareCreateRecipient
    """ A registered buyer (organization_id), or a link (name and country). """
    packages: list[SharePackage] | Unset = UNSET
    """ consignment_trace is always included. Default: trace, documents and temperature. """
    position_precision: ConsignmentShareCreatePositionPrecision | Unset = UNSET
    """ With consignment_live_position. Default none. """
    expires_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        recipient = self.recipient.to_dict()

        packages: list[str] | Unset = UNSET
        if not isinstance(self.packages, Unset):
            packages = []
            for packages_item_data in self.packages:
                packages_item: str = packages_item_data
                packages.append(packages_item)

        position_precision: str | Unset = UNSET
        if not isinstance(self.position_precision, Unset):
            position_precision = self.position_precision

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "recipient": recipient,
            }
        )
        if packages is not UNSET:
            field_dict["packages"] = packages
        if position_precision is not UNSET:
            field_dict["position_precision"] = position_precision
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.consignment_share_create_recipient import (
            ConsignmentShareCreateRecipient,
        )

        d = dict(src_dict)
        recipient = ConsignmentShareCreateRecipient.from_dict(d.pop("recipient"))

        _packages = d.pop("packages", UNSET)
        packages: list[SharePackage] | Unset = UNSET
        if _packages is not UNSET:
            packages = []
            for packages_item_data in _packages:
                packages_item = check_share_package(packages_item_data)

                packages.append(packages_item)

        _position_precision = d.pop("position_precision", UNSET)
        position_precision: ConsignmentShareCreatePositionPrecision | Unset
        if isinstance(_position_precision, Unset):
            position_precision = UNSET
        else:
            position_precision = check_consignment_share_create_position_precision(
                _position_precision
            )

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        consignment_share_create = cls(
            recipient=recipient,
            packages=packages,
            position_precision=position_precision,
            expires_at=expires_at,
        )

        return consignment_share_create
