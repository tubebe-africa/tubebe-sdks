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
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkHandoff")


@_attrs_define
class NetworkHandoff:
    """The J10 hand-off into the signed-in partner application (partner journey P1-6): a single-use token for the developer
    portal's "Continue" button. Put it in the URL fragment of the portal link (for example `#handoff=<token>`), never in
    a query string; the page that reads it removes it from the address bar, sends Referrer-Policy no-referrer, keeps it
    in memory only (never in storage, a log or analytics) and presents it once the person is signed in, as handoff_token
    when opening (or submitting) a partner application draft. It prefills the draft with this request's non-identity
    answers and records the request on the application; it grants nothing and bypasses no review. It works once, for the
    first signed-in person who presents it, for 7 days; an unknown, used or expired token answers 422
    handoff_unavailable. Shown once: a replay of the request (same Idempotency-Key and body) carries token_withheld
    instead.

    """

    object_: Literal["partner_handoff"]
    expires_at: datetime.datetime
    """ 7 days after the request was received. """
    token: str | Unset = UNSET
    """ 256 random bits, base64url without padding: safe in a URL fragment as it is. Shown once. """
    token_withheld: bool | Unset = UNSET
    """ A replay: the token was shown in the first answer only. """

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        expires_at = self.expires_at.isoformat()

        token = self.token

        token_withheld = self.token_withheld

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "expires_at": expires_at,
            }
        )
        if token is not UNSET:
            field_dict["token"] = token
        if token_withheld is not UNSET:
            field_dict["token_withheld"] = token_withheld

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["partner_handoff"], d.pop("object"))
        if object_ != "partner_handoff":
            raise ValueError(
                f"object must match const 'partner_handoff', got '{object_}'"
            )

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        token = d.pop("token", UNSET)

        token_withheld = d.pop("token_withheld", UNSET)

        network_handoff = cls(
            object_=object_,
            expires_at=expires_at,
            token=token,
            token_withheld=token_withheld,
        )

        return network_handoff
