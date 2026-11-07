# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import (
    Any,
    Literal,
    TypeVar,
    cast,
)

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="CertificateSeal")


@_attrs_define
class CertificateSeal:
    """A detached JWS (ADR-P6): verify jws over the claims bytes (claims is their base64url) with the key named kid from
    GET /directory/certification-keys.

    """

    alg: Literal["EdDSA"]
    kid: str
    jws: str
    claims: str

    def to_dict(self) -> dict[str, Any]:
        alg = self.alg

        kid = self.kid

        jws = self.jws

        claims = self.claims

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "alg": alg,
                "kid": kid,
                "jws": jws,
                "claims": claims,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        alg = cast(Literal["EdDSA"], d.pop("alg"))
        if alg != "EdDSA":
            raise ValueError(f"alg must match const 'EdDSA', got '{alg}'")

        kid = d.pop("kid")

        jws = d.pop("jws")

        claims = d.pop("claims")

        certificate_seal = cls(
            alg=alg,
            kid=kid,
            jws=jws,
            claims=claims,
        )

        return certificate_seal
