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
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.shared_delivery_summary import SharedDeliverySummary
    from ..models.shared_under import SharedUnder


T = TypeVar("T", bound="SharedDelivery")


@_attrs_define
class SharedDelivery:
    object_: Literal["shared_delivery"]
    shared_under: SharedUnder
    """ The grant a shared answer is given under. """
    as_of: datetime.datetime
    trade_ids: list[str]
    delivery: SharedDeliverySummary
    """ Delivery proof (ePOD) summary: outcome, when, quantities received per line of the covered trades, "delivery
    code verified" and "within the delivery area". Never the receiver's name, signature, photos, GPS point or notes.
    """

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        shared_under = self.shared_under.to_dict()

        as_of = self.as_of.isoformat()

        trade_ids = self.trade_ids

        delivery = self.delivery.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "shared_under": shared_under,
                "as_of": as_of,
                "trade_ids": trade_ids,
                "delivery": delivery,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shared_delivery_summary import (
            SharedDeliverySummary,
        )
        from ..models.shared_under import SharedUnder

        d = dict(src_dict)
        object_ = cast(Literal["shared_delivery"], d.pop("object"))
        if object_ != "shared_delivery":
            raise ValueError(
                f"object must match const 'shared_delivery', got '{object_}'"
            )

        shared_under = SharedUnder.from_dict(d.pop("shared_under"))

        as_of = datetime.datetime.fromisoformat(d.pop("as_of"))

        trade_ids = cast(list[str], d.pop("trade_ids"))

        delivery = SharedDeliverySummary.from_dict(d.pop("delivery"))

        shared_delivery = cls(
            object_=object_,
            shared_under=shared_under,
            as_of=as_of,
            trade_ids=trade_ids,
            delivery=delivery,
        )

        return shared_delivery
