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

from ..models.api_key_role import ApiKeyRole, check_api_key_role
from ..models.api_key_status import ApiKeyStatus, check_api_key_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.api_key_actor import ApiKeyActor


T = TypeVar("T", bound="ApiKeyIssued")


@_attrs_define
class ApiKeyIssued:
    """A new key, with what this answer alone carries."""

    id: str
    """ Also the key's OAuth client ID. """
    object_: Literal["api_key"]
    name: str
    role: ApiKeyRole | None
    """ The role it was made with; null for a developer kit's key. """
    scopes: list[str]
    """ What the key may call: the role's scopes that your plan includes and a key can carry. """
    status: ApiKeyStatus
    """ active: it works. expiring: rolled in the developer portal; it works until expires_at. revoked: refused from
    the moment it was revoked. pending or failed: never usable. """
    created_at: datetime.datetime
    created_by: ApiKeyActor
    """ Who made or ended a key: a member of your organisation (member_id), the developer portal (a sandbox kit's
    key), Tubebe (an operator's revocation) or expiry (a rolled key's overlap ended). """
    expires_at: datetime.datetime | None
    revoked_at: datetime.datetime | None
    revoked_by: ApiKeyActor | None
    api_version: str
    """ The Tubebe-Version this key's calls are served in when they send no Tubebe-Version header (DS-125): the
    latest version when the key was made. A rolled key keeps the version of the key it replaces. """
    client_id: str
    """ The OAuth client ID (the key's ID). """
    token_url: str
    """ Where the key obtains its access tokens (client credentials grant). """
    secret: str | Unset = UNSET
    """ The client secret. Returned once, in this answer only: Tubebe never stores it. An idempotent replay of the
    request (same Idempotency-Key, Idempotent-Replayed: true) carries secret_withheld instead. If it was lost,
    revoke the key and issue another. """
    secret_withheld: bool | Unset = UNSET
    """ Present (true) only on an idempotent replay; the secret was in the first answer and is not repeated. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.api_key_actor import ApiKeyActor

        id = self.id

        object_ = self.object_

        name = self.name

        role: None | str
        if isinstance(self.role, str):
            role = self.role
        else:
            role = self.role

        scopes = self.scopes

        status: str = self.status

        created_at = self.created_at.isoformat()

        created_by = self.created_by.to_dict()

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        revoked_at: None | str
        if isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        revoked_by: dict[str, Any] | None
        if isinstance(self.revoked_by, ApiKeyActor):
            revoked_by = self.revoked_by.to_dict()
        else:
            revoked_by = self.revoked_by

        api_version = self.api_version

        client_id = self.client_id

        token_url = self.token_url

        secret = self.secret

        secret_withheld = self.secret_withheld

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "name": name,
                "role": role,
                "scopes": scopes,
                "status": status,
                "created_at": created_at,
                "created_by": created_by,
                "expires_at": expires_at,
                "revoked_at": revoked_at,
                "revoked_by": revoked_by,
                "api_version": api_version,
                "client_id": client_id,
                "token_url": token_url,
            }
        )
        if secret is not UNSET:
            field_dict["secret"] = secret
        if secret_withheld is not UNSET:
            field_dict["secret_withheld"] = secret_withheld

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.api_key_actor import ApiKeyActor

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["api_key"], d.pop("object"))
        if object_ != "api_key":
            raise ValueError(f"object must match const 'api_key', got '{object_}'")

        name = d.pop("name")

        def _parse_role(data: object) -> ApiKeyRole | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                role_type_0 = check_api_key_role(data)

                return role_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApiKeyRole | None, data)

        role = _parse_role(d.pop("role"))

        scopes = cast(list[str], d.pop("scopes"))

        status = check_api_key_status(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by = ApiKeyActor.from_dict(d.pop("created_by"))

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

        def _parse_revoked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at"))

        def _parse_revoked_by(data: object) -> ApiKeyActor | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                revoked_by_type_0 = ApiKeyActor.from_dict(data)

                return revoked_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApiKeyActor | None, data)

        revoked_by = _parse_revoked_by(d.pop("revoked_by"))

        api_version = d.pop("api_version")

        client_id = d.pop("client_id")

        token_url = d.pop("token_url")

        secret = d.pop("secret", UNSET)

        secret_withheld = d.pop("secret_withheld", UNSET)

        api_key_issued = cls(
            id=id,
            object_=object_,
            name=name,
            role=role,
            scopes=scopes,
            status=status,
            created_at=created_at,
            created_by=created_by,
            expires_at=expires_at,
            revoked_at=revoked_at,
            revoked_by=revoked_by,
            api_version=api_version,
            client_id=client_id,
            token_url=token_url,
            secret=secret,
            secret_withheld=secret_withheld,
        )

        api_key_issued.additional_properties = d
        return api_key_issued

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
