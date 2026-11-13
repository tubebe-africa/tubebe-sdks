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

from ..models.connection_idle_pause_paused_reason_type_1 import (
    ConnectionIdlePausePausedReasonType1,
    check_connection_idle_pause_paused_reason_type_1,
)
from ..models.connection_idle_pause_paused_reason_type_2_type_1 import (
    ConnectionIdlePausePausedReasonType2Type1,
    check_connection_idle_pause_paused_reason_type_2_type_1,
)
from ..models.connection_idle_pause_paused_reason_type_3_type_1 import (
    ConnectionIdlePausePausedReasonType3Type1,
    check_connection_idle_pause_paused_reason_type_3_type_1,
)

T = TypeVar("T", bound="ConnectionIdlePause")


@_attrs_define
class ConnectionIdlePause:
    """The connection's dormancy (R-5), present only while connect_idle_pause_enabled is on for your organisation (off in
    the sandbox and in production). A connection with no activity for warn_after_days (50) is warned (an e-mail to your
    organisation's Admins); after pause_after_days (60), and never sooner than 10 days after the warning, Tubebe pauses
    it: its connector stops polling and syncing. Nothing is deleted, writes naming it are still accepted and nothing is
    charged for the time it is paused. An Admin resumes it (POST /connections/{id}/resume). Activity is a document
    recorded for the connection, a sync it reported with last_sync_documents above 0, or a successful write naming it in
    Tubebe-Connection; reads and sync passes that found nothing are not activity.

    """

    paused_reason: (
        ConnectionIdlePausePausedReasonType1
        | ConnectionIdlePausePausedReasonType2Type1
        | ConnectionIdlePausePausedReasonType3Type1
        | None
    )
    """ idle: paused by Tubebe for inactivity; owner: paused by your organisation; null while not paused. """
    paused_at: datetime.datetime | None
    last_activity_at: datetime.datetime | None
    """ The connection's last activity (its creation or last resume at the earliest). """
    warned_at: datetime.datetime | None
    """ The warning of the current idle stretch, or null. """
    pauses_at: datetime.datetime | None
    """ For an active connection: the earliest Tubebe pauses it if nothing happens before. Null otherwise. """
    warn_after_days: Literal[50]
    pause_after_days: Literal[60]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        paused_reason: None | str
        if (
            isinstance(self.paused_reason, str)
            or isinstance(self.paused_reason, str)
            or isinstance(self.paused_reason, str)
        ):
            paused_reason = self.paused_reason
        else:
            paused_reason = self.paused_reason

        paused_at: None | str
        if isinstance(self.paused_at, datetime.datetime):
            paused_at = self.paused_at.isoformat()
        else:
            paused_at = self.paused_at

        last_activity_at: None | str
        if isinstance(self.last_activity_at, datetime.datetime):
            last_activity_at = self.last_activity_at.isoformat()
        else:
            last_activity_at = self.last_activity_at

        warned_at: None | str
        if isinstance(self.warned_at, datetime.datetime):
            warned_at = self.warned_at.isoformat()
        else:
            warned_at = self.warned_at

        pauses_at: None | str
        if isinstance(self.pauses_at, datetime.datetime):
            pauses_at = self.pauses_at.isoformat()
        else:
            pauses_at = self.pauses_at

        warn_after_days = self.warn_after_days

        pause_after_days = self.pause_after_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "paused_reason": paused_reason,
                "paused_at": paused_at,
                "last_activity_at": last_activity_at,
                "warned_at": warned_at,
                "pauses_at": pauses_at,
                "warn_after_days": warn_after_days,
                "pause_after_days": pause_after_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_paused_reason(
            data: object,
        ) -> (
            ConnectionIdlePausePausedReasonType1
            | ConnectionIdlePausePausedReasonType2Type1
            | ConnectionIdlePausePausedReasonType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_reason_type_1 = check_connection_idle_pause_paused_reason_type_1(
                    data
                )

                return paused_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_reason_type_2_type_1 = (
                    check_connection_idle_pause_paused_reason_type_2_type_1(data)
                )

                return paused_reason_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_reason_type_3_type_1 = (
                    check_connection_idle_pause_paused_reason_type_3_type_1(data)
                )

                return paused_reason_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ConnectionIdlePausePausedReasonType1
                | ConnectionIdlePausePausedReasonType2Type1
                | ConnectionIdlePausePausedReasonType3Type1
                | None,
                data,
            )

        paused_reason = _parse_paused_reason(d.pop("paused_reason"))

        def _parse_paused_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_at_type_0 = datetime.datetime.fromisoformat(data)

                return paused_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        paused_at = _parse_paused_at(d.pop("paused_at"))

        def _parse_last_activity_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_activity_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_activity_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_activity_at = _parse_last_activity_at(d.pop("last_activity_at"))

        def _parse_warned_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                warned_at_type_0 = datetime.datetime.fromisoformat(data)

                return warned_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        warned_at = _parse_warned_at(d.pop("warned_at"))

        def _parse_pauses_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pauses_at_type_0 = datetime.datetime.fromisoformat(data)

                return pauses_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        pauses_at = _parse_pauses_at(d.pop("pauses_at"))

        warn_after_days = cast(Literal[50], d.pop("warn_after_days"))
        if warn_after_days != 50:
            raise ValueError(
                f"warn_after_days must match const 50, got '{warn_after_days}'"
            )

        pause_after_days = cast(Literal[60], d.pop("pause_after_days"))
        if pause_after_days != 60:
            raise ValueError(
                f"pause_after_days must match const 60, got '{pause_after_days}'"
            )

        connection_idle_pause = cls(
            paused_reason=paused_reason,
            paused_at=paused_at,
            last_activity_at=last_activity_at,
            warned_at=warned_at,
            pauses_at=pauses_at,
            warn_after_days=warn_after_days,
            pause_after_days=pause_after_days,
        )

        connection_idle_pause.additional_properties = d
        return connection_idle_pause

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
