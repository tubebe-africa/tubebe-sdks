# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.credential_ref_store import CredentialRefStore, check_credential_ref_store

T = TypeVar("T", bound="CredentialRef")


@_attrs_define
class CredentialRef:
    """Where the connector keeps the external system's credential (a token, a key, a service user's password): the store
    and the name of the entry in it, optionally the public fingerprint of a key or certificate and when the credential
    expires. Tubebe never receives or stores the credential; the connector reads it from the store.

    """

    store: CredentialRefStore
    """ connector_config: the connector's own configuration in your system. customer_vault: your secrets vault.
    os_keychain: the keychain of the machine the connector runs on. integration_platform: your integration
    platform's credential store. oauth_grant: an OAuth grant your organisation made in the external system. Clients
    must tolerate new values. """
    name: str
    """ The name of the entry in that store, for example erp/tubebe-connector. """
    fingerprint: None | str
    """ The public fingerprint of a key or certificate, when the credential is one. """
    expires_at: datetime.datetime | None
    """ When the credential expires, as you recorded it. """
    set_by: str
    """ Who set the reference: a membership ID, or the client of a connector. """
    set_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        store: str = self.store

        name = self.name

        fingerprint: None | str
        fingerprint = self.fingerprint

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        set_by = self.set_by

        set_at = self.set_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "store": store,
                "name": name,
                "fingerprint": fingerprint,
                "expires_at": expires_at,
                "set_by": set_by,
                "set_at": set_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        store = check_credential_ref_store(d.pop("store"))

        name = d.pop("name")

        def _parse_fingerprint(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        fingerprint = _parse_fingerprint(d.pop("fingerprint"))

        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        set_by = d.pop("set_by")

        set_at = datetime.datetime.fromisoformat(d.pop("set_at"))

        credential_ref = cls(
            store=store,
            name=name,
            fingerprint=fingerprint,
            expires_at=expires_at,
            set_by=set_by,
            set_at=set_at,
        )

        credential_ref.additional_properties = d
        return credential_ref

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
