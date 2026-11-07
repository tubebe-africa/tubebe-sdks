# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.invitation_email_delivery_status import (
    InvitationEmailDeliveryStatus,
    check_invitation_email_delivery_status,
)

T = TypeVar("T", bound="InvitationEmailDelivery")


@_attrs_define
class InvitationEmailDelivery:
    """Whether Tubebe e-mailed the acceptance link to the invited address, from no-reply@tubebe.africa, after the
    invitation was created. Only in the first answer that creates the invitation; an idempotent replay of the create has
    it only when not_configured (the e-mail is never sent twice).

    """

    status: InvitationEmailDeliveryStatus
    """ sent: the mail server accepted the e-mail; not_configured: this environment sends no invitation e-mail;
    failed: it was not sent. Unless sent, pass accept_url on yourself. """

    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        status = check_invitation_email_delivery_status(d.pop("status"))

        invitation_email_delivery = cls(
            status=status,
        )

        return invitation_email_delivery
