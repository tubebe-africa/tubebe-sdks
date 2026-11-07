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
from typing_extensions import Self

from ..models.share_package import SharePackage, check_share_package
from ..models.shared_under_2_position_precision import (
    SharedUnder2PositionPrecision,
    check_shared_under_2_position_precision,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.directory_party import DirectoryParty
    from ..models.shared_under_2_recipient import SharedUnder2Recipient


T = TypeVar("T", bound="SharedUnder2")


@_attrs_define
class SharedUnder2:
    share_id: str
    grantor: DirectoryParty
    """ An organisation as a shared view shows it: registered business name and Trade Address only (directory data).
    A sole trader's name is withheld (name_withheld true). """
    purpose: Literal["supply_chain_traceability"]
    packages: list[SharePackage]
    position_precision: SharedUnder2PositionPrecision
    expires_at: datetime.datetime
    recipient: SharedUnder2Recipient | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        share_id = self.share_id

        grantor = self.grantor.to_dict()

        purpose = self.purpose

        packages = []
        for packages_item_data in self.packages:
            packages_item: str = packages_item_data
            packages.append(packages_item)

        position_precision: str = self.position_precision

        expires_at = self.expires_at.isoformat()

        recipient: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recipient, Unset):
            recipient = self.recipient.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "share_id": share_id,
                "grantor": grantor,
                "purpose": purpose,
                "packages": packages,
                "position_precision": position_precision,
                "expires_at": expires_at,
            }
        )
        if recipient is not UNSET:
            field_dict["recipient"] = recipient

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.directory_party import DirectoryParty
        from ..models.shared_under_2_recipient import (
            SharedUnder2Recipient,
        )

        d = dict(src_dict)
        share_id = d.pop("share_id")

        grantor = DirectoryParty.from_dict(d.pop("grantor"))

        purpose = cast(Literal["supply_chain_traceability"], d.pop("purpose"))
        if purpose != "supply_chain_traceability":
            raise ValueError(
                f"purpose must match const 'supply_chain_traceability', got '{purpose}'"
            )

        packages = []
        _packages = d.pop("packages")
        for packages_item_data in _packages:
            packages_item = check_share_package(packages_item_data)

            packages.append(packages_item)

        position_precision = check_shared_under_2_position_precision(
            d.pop("position_precision")
        )

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        _recipient = d.pop("recipient", UNSET)
        recipient: SharedUnder2Recipient | Unset
        if isinstance(_recipient, Unset):
            recipient = UNSET
        else:
            recipient = SharedUnder2Recipient.from_dict(_recipient)

        shared_under_2 = cls(
            share_id=share_id,
            grantor=grantor,
            purpose=purpose,
            packages=packages,
            position_precision=position_precision,
            expires_at=expires_at,
            recipient=recipient,
        )

        return shared_under_2
