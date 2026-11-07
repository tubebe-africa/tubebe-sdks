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

from ..models.consignment_share_position_precision import (
    ConsignmentSharePositionPrecision,
    check_consignment_share_position_precision,
)
from ..models.consignment_share_status import (
    ConsignmentShareStatus,
    check_consignment_share_status,
)
from ..models.share_package import SharePackage, check_share_package
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.consignment_share_recipient import ConsignmentShareRecipient
    from ..models.consignment_share_summary import ConsignmentShareSummary


T = TypeVar("T", bound="ConsignmentShareCreated")


@_attrs_define
class ConsignmentShareCreated:
    id: str
    object_: Literal["consignment_share"]
    consignment_id: str
    recipient: ConsignmentShareRecipient
    purpose: Literal["supply_chain_traceability"]
    packages: list[SharePackage]
    position_precision: ConsignmentSharePositionPrecision
    status: ConsignmentShareStatus
    granted_at: datetime.datetime
    expires_at: datetime.datetime
    summary: ConsignmentShareSummary
    wording_version: str
    reads: int
    revoked_at: datetime.datetime | None | Unset = UNSET
    last_read_at: datetime.datetime | None | Unset = UNSET
    link_token: str | Unset = UNSET
    """ Shown once (a link share): the shared-access page is /trace#<link_token>. Only its SHA-256 is kept. """
    link_token_withheld: bool | Unset = UNSET
    """ On an Idempotency-Key replay, in place of link_token. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        consignment_id = self.consignment_id

        recipient = self.recipient.to_dict()

        purpose = self.purpose

        packages = []
        for packages_item_data in self.packages:
            packages_item: str = packages_item_data
            packages.append(packages_item)

        position_precision: str = self.position_precision

        status: str = self.status

        granted_at = self.granted_at.isoformat()

        expires_at = self.expires_at.isoformat()

        summary = self.summary.to_dict()

        wording_version = self.wording_version

        reads = self.reads

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        last_read_at: None | str | Unset
        if isinstance(self.last_read_at, Unset):
            last_read_at = UNSET
        elif isinstance(self.last_read_at, datetime.datetime):
            last_read_at = self.last_read_at.isoformat()
        else:
            last_read_at = self.last_read_at

        link_token = self.link_token

        link_token_withheld = self.link_token_withheld

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "consignment_id": consignment_id,
                "recipient": recipient,
                "purpose": purpose,
                "packages": packages,
                "position_precision": position_precision,
                "status": status,
                "granted_at": granted_at,
                "expires_at": expires_at,
                "summary": summary,
                "wording_version": wording_version,
                "reads": reads,
            }
        )
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if last_read_at is not UNSET:
            field_dict["last_read_at"] = last_read_at
        if link_token is not UNSET:
            field_dict["link_token"] = link_token
        if link_token_withheld is not UNSET:
            field_dict["link_token_withheld"] = link_token_withheld

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.consignment_share_recipient import (
            ConsignmentShareRecipient,
        )
        from ..models.consignment_share_summary import (
            ConsignmentShareSummary,
        )

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["consignment_share"], d.pop("object"))
        if object_ != "consignment_share":
            raise ValueError(
                f"object must match const 'consignment_share', got '{object_}'"
            )

        consignment_id = d.pop("consignment_id")

        recipient = ConsignmentShareRecipient.from_dict(d.pop("recipient"))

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

        position_precision = check_consignment_share_position_precision(
            d.pop("position_precision")
        )

        status = check_consignment_share_status(d.pop("status"))

        granted_at = datetime.datetime.fromisoformat(d.pop("granted_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        summary = ConsignmentShareSummary.from_dict(d.pop("summary"))

        wording_version = d.pop("wording_version")

        reads = d.pop("reads")

        def _parse_revoked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at", UNSET))

        def _parse_last_read_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_nullable_timestamp_type_0 = (
                    datetime.datetime.fromisoformat(data)
                )

                return componentsschemas_nullable_timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_read_at = _parse_last_read_at(d.pop("last_read_at", UNSET))

        link_token = d.pop("link_token", UNSET)

        link_token_withheld = d.pop("link_token_withheld", UNSET)

        consignment_share_created = cls(
            id=id,
            object_=object_,
            consignment_id=consignment_id,
            recipient=recipient,
            purpose=purpose,
            packages=packages,
            position_precision=position_precision,
            status=status,
            granted_at=granted_at,
            expires_at=expires_at,
            summary=summary,
            wording_version=wording_version,
            reads=reads,
            revoked_at=revoked_at,
            last_read_at=last_read_at,
            link_token=link_token,
            link_token_withheld=link_token_withheld,
        )

        consignment_share_created.additional_properties = d
        return consignment_share_created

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
