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

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_handoff import NetworkHandoff


T = TypeVar("T", bound="NetworkRequestReceipt")


@_attrs_define
class NetworkRequestReceipt:
    """The same answer for every accepted request, new or not. The reference unlocks nothing; quote it when you write to
    Tubebe. handoff is present only for a J10 ("Build on Tubebe") recommendation, in the sandbox, while the partner
    journey is on; it then has the same shape whether the request was new or not.

    """

    object_: Literal["network_request_receipt"]
    reference: str
    status: Literal["received"]
    received_at: datetime.datetime
    handoff: NetworkHandoff | Unset = UNSET
    """ The J10 hand-off into the signed-in partner application (partner journey P1-6): a single-use token for the
    developer portal's "Continue" button. Put it in the URL fragment of the portal link (for example
    `#handoff=<token>`), never in a query string; the page that reads it removes it from the address bar, sends
    Referrer-Policy no-referrer, keeps it in memory only (never in storage, a log or analytics) and presents it once
    the person is signed in, as handoff_token when opening (or submitting) a partner application draft. It prefills
    the draft with this request's non-identity answers and records the request on the application; it grants nothing
    and bypasses no review. It works once, for the first signed-in person who presents it, for 7 days; an unknown,
    used or expired token answers 422 handoff_unavailable. Shown once: a replay of the request (same Idempotency-Key
    and body) carries token_withheld instead. """

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        reference = self.reference

        status = self.status

        received_at = self.received_at.isoformat()

        handoff: dict[str, Any] | Unset = UNSET
        if not isinstance(self.handoff, Unset):
            handoff = self.handoff.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "reference": reference,
                "status": status,
                "received_at": received_at,
            }
        )
        if handoff is not UNSET:
            field_dict["handoff"] = handoff

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.network_handoff import NetworkHandoff

        d = dict(src_dict)
        object_ = cast(Literal["network_request_receipt"], d.pop("object"))
        if object_ != "network_request_receipt":
            raise ValueError(
                f"object must match const 'network_request_receipt', got '{object_}'"
            )

        reference = d.pop("reference")

        status = cast(Literal["received"], d.pop("status"))
        if status != "received":
            raise ValueError(f"status must match const 'received', got '{status}'")

        received_at = datetime.datetime.fromisoformat(d.pop("received_at"))

        _handoff = d.pop("handoff", UNSET)
        handoff: NetworkHandoff | Unset
        if isinstance(_handoff, Unset):
            handoff = UNSET
        else:
            handoff = NetworkHandoff.from_dict(_handoff)

        network_request_receipt = cls(
            object_=object_,
            reference=reference,
            status=status,
            received_at=received_at,
            handoff=handoff,
        )

        return network_request_receipt
