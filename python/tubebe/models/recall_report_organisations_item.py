# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.recall_report_organisations_item_status import (
    RecallReportOrganisationsItemStatus,
    check_recall_report_organisations_item_status,
)

T = TypeVar("T", bound="RecallReportOrganisationsItem")


@_attrs_define
class RecallReportOrganisationsItem:
    organisation: str
    organisation_id: str
    roles: list[str]
    on_hand: str
    quarantined: str
    status: RecallReportOrganisationsItemStatus
    acknowledged_at: datetime.datetime | None
    return_requested_at: datetime.datetime | None
    late: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        organisation = self.organisation

        organisation_id = self.organisation_id

        roles = self.roles

        on_hand = self.on_hand

        quarantined = self.quarantined

        status: str = self.status

        acknowledged_at: None | str
        if isinstance(self.acknowledged_at, datetime.datetime):
            acknowledged_at = self.acknowledged_at.isoformat()
        else:
            acknowledged_at = self.acknowledged_at

        return_requested_at: None | str
        if isinstance(self.return_requested_at, datetime.datetime):
            return_requested_at = self.return_requested_at.isoformat()
        else:
            return_requested_at = self.return_requested_at

        late = self.late

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "organisation": organisation,
                "organisation_id": organisation_id,
                "roles": roles,
                "on_hand": on_hand,
                "quarantined": quarantined,
                "status": status,
                "acknowledged_at": acknowledged_at,
                "return_requested_at": return_requested_at,
                "late": late,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        organisation = d.pop("organisation")

        organisation_id = d.pop("organisation_id")

        roles = cast(list[str], d.pop("roles"))

        on_hand = d.pop("on_hand")

        quarantined = d.pop("quarantined")

        status = check_recall_report_organisations_item_status(d.pop("status"))

        def _parse_acknowledged_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acknowledged_at_type_0 = datetime.datetime.fromisoformat(data)

                return acknowledged_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        acknowledged_at = _parse_acknowledged_at(d.pop("acknowledged_at"))

        def _parse_return_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                return_requested_at_type_0 = datetime.datetime.fromisoformat(data)

                return return_requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        return_requested_at = _parse_return_requested_at(d.pop("return_requested_at"))

        late = d.pop("late")

        recall_report_organisations_item = cls(
            organisation=organisation,
            organisation_id=organisation_id,
            roles=roles,
            on_hand=on_hand,
            quarantined=quarantined,
            status=status,
            acknowledged_at=acknowledged_at,
            return_requested_at=return_requested_at,
            late=late,
        )

        recall_report_organisations_item.additional_properties = d
        return recall_report_organisations_item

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
