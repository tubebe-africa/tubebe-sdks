# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.credential_ref_input_store import (
    CredentialRefInputStore,
    check_credential_ref_input_store,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CredentialRefInput")


@_attrs_define
class CredentialRefInput:
    """A reference to where the connector keeps the credential, never the credential: a value that looks like a secret (a
    PEM block, a bearer token, a JSON web token, a long random string) is refused (422 looks_like_a_secret).

    """

    store: CredentialRefInputStore
    name: str
    """ The name of the entry in that store (printable text). """
    fingerprint: str | Unset = UNSET
    """ A public fingerprint: SHA256:<base64> (OpenSSH), or colon-separated hex pairs of a SHA-1 or SHA-256 digest
    (422 must_be_a_public_fingerprint). """
    expires_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        store: str = self.store

        name = self.name

        fingerprint = self.fingerprint

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "store": store,
                "name": name,
            }
        )
        if fingerprint is not UNSET:
            field_dict["fingerprint"] = fingerprint
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        store = check_credential_ref_input_store(d.pop("store"))

        name = d.pop("name")

        fingerprint = d.pop("fingerprint", UNSET)

        _expires_at = d.pop("expires_at", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        credential_ref_input = cls(
            store=store,
            name=name,
            fingerprint=fingerprint,
            expires_at=expires_at,
        )

        return credential_ref_input
