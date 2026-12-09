# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.device_signing_key_status import (
    DeviceSigningKeyStatus,
    check_device_signing_key_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceSigningKey")


@_attrs_define
class DeviceSigningKey:
    id: str
    object_: Literal["device_signing_key"]
    device_id: str
    name: str
    algorithm: Literal["ed25519"]
    public_key: str
    """ Raw 32-byte Ed25519 public key, base64url without padding. """
    not_before: datetime.datetime
    expires_at: datetime.datetime
    status: DeviceSigningKeyStatus
    created_at: datetime.datetime
    superseded_by: None | str | Unset = UNSET
    revoked_at: datetime.datetime | None | Unset = UNSET
    last_used_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        device_id = self.device_id

        name = self.name

        algorithm = self.algorithm

        public_key = self.public_key

        not_before = self.not_before.isoformat()

        expires_at = self.expires_at.isoformat()

        status: str = self.status

        created_at = self.created_at.isoformat()

        superseded_by: None | str | Unset
        if isinstance(self.superseded_by, Unset):
            superseded_by = UNSET
        else:
            superseded_by = self.superseded_by

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        last_used_at: None | str | Unset
        if isinstance(self.last_used_at, Unset):
            last_used_at = UNSET
        elif isinstance(self.last_used_at, datetime.datetime):
            last_used_at = self.last_used_at.isoformat()
        else:
            last_used_at = self.last_used_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "device_id": device_id,
                "name": name,
                "algorithm": algorithm,
                "public_key": public_key,
                "not_before": not_before,
                "expires_at": expires_at,
                "status": status,
                "created_at": created_at,
            }
        )
        if superseded_by is not UNSET:
            field_dict["superseded_by"] = superseded_by
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["device_signing_key"], d.pop("object"))
        if object_ != "device_signing_key":
            raise ValueError(
                f"object must match const 'device_signing_key', got '{object_}'"
            )

        device_id = d.pop("device_id")

        name = d.pop("name")

        algorithm = cast(Literal["ed25519"], d.pop("algorithm"))
        if algorithm != "ed25519":
            raise ValueError(f"algorithm must match const 'ed25519', got '{algorithm}'")

        public_key = d.pop("public_key")

        not_before = datetime.datetime.fromisoformat(d.pop("not_before"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        status = check_device_signing_key_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_superseded_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        superseded_by = _parse_superseded_by(d.pop("superseded_by", UNSET))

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

        def _parse_last_used_at(data: object) -> datetime.datetime | None | Unset:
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

        last_used_at = _parse_last_used_at(d.pop("last_used_at", UNSET))

        device_signing_key = cls(
            id=id,
            object_=object_,
            device_id=device_id,
            name=name,
            algorithm=algorithm,
            public_key=public_key,
            not_before=not_before,
            expires_at=expires_at,
            status=status,
            created_at=created_at,
            superseded_by=superseded_by,
            revoked_at=revoked_at,
            last_used_at=last_used_at,
        )

        device_signing_key.additional_properties = d
        return device_signing_key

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
