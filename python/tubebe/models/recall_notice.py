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
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.recall_notice_roles_item import (
    RecallNoticeRolesItem,
    check_recall_notice_roles_item,
)
from ..models.recall_notice_status import RecallNoticeStatus, check_recall_notice_status

if TYPE_CHECKING:
    from ..models.recall import Recall


T = TypeVar("T", bound="RecallNotice")


@_attrs_define
class RecallNotice:
    """A recall of a batch your organisation handled (held, bought, sold, shipped, carried, checked or dispensed). It is
    the critical Control Tower alert recall_notice until a person acknowledges it and, while you still hold
    unquarantined stock of the batch, after. Withdrawn when the brand owner withdraws the recall.

    """

    id: str
    object_: Literal["recall_notice"]
    recall: Recall
    """ A batch recall by the brand owner of a GTIN, readable by every participant. While active, every verification
    of a pack of a recalled batch is invalid (do_not_use, reason recalled), order and despatch lines naming the
    batch are refused, and stock movements that keep it in circulation raise a recalled_batch inventory exception.
    Withdrawn: issued in error; the batches are no longer recalled. """
    roles: list[RecallNoticeRolesItem]
    """ How you handled the batch. """
    status: RecallNoticeStatus
    on_hand: str
    """ What you hold of the recalled batches now (your stock movements), as a decimal string. """
    quarantined: str
    """ Of that, quarantined, as a decimal string. """
    acknowledged_at: datetime.datetime | None
    quarantined_at: datetime.datetime | None
    """ When you last quarantined the batch with quarantine-and-return. """
    return_requested_at: datetime.datetime | None
    """ When you asked the brand owner to take the stock back. """
    late: bool
    """ You handled the batch after the recall was issued. """
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        recall = self.recall.to_dict()

        roles = []
        for roles_item_data in self.roles:
            roles_item: str = roles_item_data
            roles.append(roles_item)

        status: str = self.status

        on_hand = self.on_hand

        quarantined = self.quarantined

        acknowledged_at: None | str
        if isinstance(self.acknowledged_at, datetime.datetime):
            acknowledged_at = self.acknowledged_at.isoformat()
        else:
            acknowledged_at = self.acknowledged_at

        quarantined_at: None | str
        if isinstance(self.quarantined_at, datetime.datetime):
            quarantined_at = self.quarantined_at.isoformat()
        else:
            quarantined_at = self.quarantined_at

        return_requested_at: None | str
        if isinstance(self.return_requested_at, datetime.datetime):
            return_requested_at = self.return_requested_at.isoformat()
        else:
            return_requested_at = self.return_requested_at

        late = self.late

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "recall": recall,
                "roles": roles,
                "status": status,
                "on_hand": on_hand,
                "quarantined": quarantined,
                "acknowledged_at": acknowledged_at,
                "quarantined_at": quarantined_at,
                "return_requested_at": return_requested_at,
                "late": late,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recall import Recall

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["recall_notice"], d.pop("object"))
        if object_ != "recall_notice":
            raise ValueError(
                f"object must match const 'recall_notice', got '{object_}'"
            )

        recall = Recall.from_dict(d.pop("recall"))

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = check_recall_notice_roles_item(roles_item_data)

            roles.append(roles_item)

        status = check_recall_notice_status(d.pop("status"))

        on_hand = d.pop("on_hand")

        quarantined = d.pop("quarantined")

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

        def _parse_quarantined_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                quarantined_at_type_0 = datetime.datetime.fromisoformat(data)

                return quarantined_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        quarantined_at = _parse_quarantined_at(d.pop("quarantined_at"))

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

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        recall_notice = cls(
            id=id,
            object_=object_,
            recall=recall,
            roles=roles,
            status=status,
            on_hand=on_hand,
            quarantined=quarantined,
            acknowledged_at=acknowledged_at,
            quarantined_at=quarantined_at,
            return_requested_at=return_requested_at,
            late=late,
            created_at=created_at,
            updated_at=updated_at,
        )

        recall_notice.additional_properties = d
        return recall_notice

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
