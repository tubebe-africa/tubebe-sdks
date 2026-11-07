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

from ..models.device_key_scope import DeviceKeyScope, check_device_key_scope
from ..models.device_key_status import DeviceKeyStatus, check_device_key_status
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceKeyCreated")


@_attrs_define
class DeviceKeyCreated:
    id: str
    object_: Literal["device_key"]
    name: str
    scope: DeviceKeyScope
    rate_per_second: int
    burst: int
    status: DeviceKeyStatus
    created_at: datetime.datetime
    device_id: None | str | Unset = UNSET
    revoked_at: datetime.datetime | None | Unset = UNSET
    last_used_at: datetime.datetime | None | Unset = UNSET
    key: str | Unset = UNSET
    """ Shown once: send it in the Tubebe-Device-Key header. Only its SHA-256 is kept. """
    key_withheld: bool | Unset = UNSET
    """ On an Idempotency-Key replay, in place of key. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        name = self.name

        scope: str = self.scope

        rate_per_second = self.rate_per_second

        burst = self.burst

        status: str = self.status

        created_at = self.created_at.isoformat()

        device_id: None | str | Unset
        if isinstance(self.device_id, Unset):
            device_id = UNSET
        else:
            device_id = self.device_id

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

        key = self.key

        key_withheld = self.key_withheld

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "name": name,
                "scope": scope,
                "rate_per_second": rate_per_second,
                "burst": burst,
                "status": status,
                "created_at": created_at,
            }
        )
        if device_id is not UNSET:
            field_dict["device_id"] = device_id
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at
        if key is not UNSET:
            field_dict["key"] = key
        if key_withheld is not UNSET:
            field_dict["key_withheld"] = key_withheld

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["device_key"], d.pop("object"))
        if object_ != "device_key":
            raise ValueError(f"object must match const 'device_key', got '{object_}'")

        name = d.pop("name")

        scope = check_device_key_scope(d.pop("scope"))

        rate_per_second = d.pop("rate_per_second")

        burst = d.pop("burst")

        status = check_device_key_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_device_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_id = _parse_device_id(d.pop("device_id", UNSET))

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

        key = d.pop("key", UNSET)

        key_withheld = d.pop("key_withheld", UNSET)

        device_key_created = cls(
            id=id,
            object_=object_,
            name=name,
            scope=scope,
            rate_per_second=rate_per_second,
            burst=burst,
            status=status,
            created_at=created_at,
            device_id=device_id,
            revoked_at=revoked_at,
            last_used_at=last_used_at,
            key=key,
            key_withheld=key_withheld,
        )

        device_key_created.additional_properties = d
        return device_key_created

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
