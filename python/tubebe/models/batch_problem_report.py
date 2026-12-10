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

from ..models.batch_problem_report_reason import (
    BatchProblemReportReason,
    check_batch_problem_report_reason,
)
from ..models.batch_problem_report_status import (
    BatchProblemReportStatus,
    check_batch_problem_report_status,
)

T = TypeVar("T", bound="BatchProblemReport")


@_attrs_define
class BatchProblemReport:
    """A problem with a batch, reported to its brand owner by an organisation that handled it. Read by the reporter and the
    brand owner; open until the brand owner recalls the batch naming it, or dismisses it with a note.

    """

    id: str
    object_: Literal["batch_problem_report"]
    reporter_id: str
    brand_id: str
    gtin: str
    batch: str
    reason: BatchProblemReportReason
    note: str
    status: BatchProblemReportStatus
    recall_id: None | str
    response_note: None | str
    responded_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_

        reporter_id = self.reporter_id

        brand_id = self.brand_id

        gtin = self.gtin

        batch = self.batch

        reason: str = self.reason

        note = self.note

        status: str = self.status

        recall_id: None | str
        recall_id = self.recall_id

        response_note: None | str
        response_note = self.response_note

        responded_at: None | str
        if isinstance(self.responded_at, datetime.datetime):
            responded_at = self.responded_at.isoformat()
        else:
            responded_at = self.responded_at

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "reporter_id": reporter_id,
                "brand_id": brand_id,
                "gtin": gtin,
                "batch": batch,
                "reason": reason,
                "note": note,
                "status": status,
                "recall_id": recall_id,
                "response_note": response_note,
                "responded_at": responded_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["batch_problem_report"], d.pop("object"))
        if object_ != "batch_problem_report":
            raise ValueError(
                f"object must match const 'batch_problem_report', got '{object_}'"
            )

        reporter_id = d.pop("reporter_id")

        brand_id = d.pop("brand_id")

        gtin = d.pop("gtin")

        batch = d.pop("batch")

        reason = check_batch_problem_report_reason(d.pop("reason"))

        note = d.pop("note")

        status = check_batch_problem_report_status(d.pop("status"))

        def _parse_recall_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        recall_id = _parse_recall_id(d.pop("recall_id"))

        def _parse_response_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        response_note = _parse_response_note(d.pop("response_note"))

        def _parse_responded_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                responded_at_type_0 = datetime.datetime.fromisoformat(data)

                return responded_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        responded_at = _parse_responded_at(d.pop("responded_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        batch_problem_report = cls(
            id=id,
            object_=object_,
            reporter_id=reporter_id,
            brand_id=brand_id,
            gtin=gtin,
            batch=batch,
            reason=reason,
            note=note,
            status=status,
            recall_id=recall_id,
            response_note=response_note,
            responded_at=responded_at,
            created_at=created_at,
            updated_at=updated_at,
        )

        batch_problem_report.additional_properties = d
        return batch_problem_report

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
