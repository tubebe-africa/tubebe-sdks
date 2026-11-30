# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="EvidenceTrustNotaries")


@_attrs_define
class EvidenceTrustNotaries:
    rekor_public_key_pem: None | str
    tsa_ca_chain_pem: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rekor_public_key_pem: None | str
        rekor_public_key_pem = self.rekor_public_key_pem

        tsa_ca_chain_pem: None | str
        tsa_ca_chain_pem = self.tsa_ca_chain_pem

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rekor_public_key_pem": rekor_public_key_pem,
                "tsa_ca_chain_pem": tsa_ca_chain_pem,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_rekor_public_key_pem(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        rekor_public_key_pem = _parse_rekor_public_key_pem(
            d.pop("rekor_public_key_pem")
        )

        def _parse_tsa_ca_chain_pem(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tsa_ca_chain_pem = _parse_tsa_ca_chain_pem(d.pop("tsa_ca_chain_pem"))

        evidence_trust_notaries = cls(
            rekor_public_key_pem=rekor_public_key_pem,
            tsa_ca_chain_pem=tsa_ca_chain_pem,
        )

        evidence_trust_notaries.additional_properties = d
        return evidence_trust_notaries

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
