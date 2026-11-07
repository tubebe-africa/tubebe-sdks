# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="NetworkRequestStatusLinkCreate")


@_attrs_define
class NetworkRequestStatusLinkCreate:
    reference: str
    """ The reference in the confirmation e-mail. """
    email: str
    """ The contact e-mail given with the request. Compared with the one on record, never stored or logged; the link
    goes to the one on record. """

    def to_dict(self) -> dict[str, Any]:
        reference = self.reference

        email = self.email

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reference": reference,
                "email": email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reference = d.pop("reference")

        email = d.pop("email")

        network_request_status_link_create = cls(
            reference=reference,
            email=email,
        )

        return network_request_status_link_create
