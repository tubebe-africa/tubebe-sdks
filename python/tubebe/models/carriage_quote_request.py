# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

T = TypeVar("T", bound="CarriageQuoteRequest")


@_attrs_define
class CarriageQuoteRequest:
    """A request carries no price."""

    shipment_id: str
    """ A booked shipment you ship or carry, with a carrier other than its shipper. """

    def to_dict(self) -> dict[str, Any]:
        shipment_id = self.shipment_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shipment_id": shipment_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        shipment_id = d.pop("shipment_id")

        carriage_quote_request = cls(
            shipment_id=shipment_id,
        )

        return carriage_quote_request
