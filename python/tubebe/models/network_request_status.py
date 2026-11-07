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
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.network_request_status_next_step import (
    NetworkRequestStatusNextStep,
    check_network_request_status_next_step,
)
from ..models.network_request_status_status import (
    NetworkRequestStatusStatus,
    check_network_request_status_status,
)

T = TypeVar("T", bound="NetworkRequestStatus")


@_attrs_define
class NetworkRequestStatus:
    object_: Literal["network_request_status"]
    reference: str
    status: NetworkRequestStatusStatus
    """ received: not looked at yet. in_review: a person at Tubebe is reviewing it. information_requested: Tubebe
    asked you for more information. onboarding: it moves forward; Tubebe completes the onboarding and the checks on
    the business, then the contract. active: the organisation is active on Tubebe. closed: the request is closed.
    """
    next_step: NetworkRequestStatusNextStep
    """ review: Tubebe reviews the request and contacts you. reply: answer what Tubebe asked you. onboarding: Tubebe
    contacts you for what the onboarding needs. sign_in: sign in to the Tubebe Workspace. none: nothing. """
    received_on: datetime.date
    """ The day the request was received, in Nairobi. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        reference = self.reference

        status: str = self.status

        next_step: str = self.next_step

        received_on = self.received_on.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "reference": reference,
                "status": status,
                "next_step": next_step,
                "received_on": received_on,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["network_request_status"], d.pop("object"))
        if object_ != "network_request_status":
            raise ValueError(
                f"object must match const 'network_request_status', got '{object_}'"
            )

        reference = d.pop("reference")

        status = check_network_request_status_status(d.pop("status"))

        next_step = check_network_request_status_next_step(d.pop("next_step"))

        received_on = datetime.date.fromisoformat(d.pop("received_on"))

        network_request_status = cls(
            object_=object_,
            reference=reference,
            status=status,
            next_step=next_step,
            received_on=received_on,
        )

        network_request_status.additional_properties = d
        return network_request_status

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
