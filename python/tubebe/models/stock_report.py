# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.stock_kra_type import StockKRAType, check_stock_kra_type
from ..models.stock_report_object import StockReportObject, check_stock_report_object
from ..models.stock_report_status import StockReportStatus, check_stock_report_status
from ..models.stock_report_stock_master_status import (
    StockReportStockMasterStatus,
    check_stock_report_stock_master_status,
)
from ..models.stock_skip_reason import StockSkipReason, check_stock_skip_reason

if TYPE_CHECKING:
    from ..models.stock_report_failure import StockReportFailure
    from ..models.stock_report_line import StockReportLine


T = TypeVar("T", bound="StockReport")


@_attrs_define
class StockReport:
    """One inventory movement as reported to KRA (S-01 /insertStockIO). Inventory movements are the one stock ledger: a
    stock report derives from one movement, never from an invoice. After an accepted movement Tubebe sends the item's
    remaining quantity (/saveStockMaster), shown as stock_master_status.

    """

    id: str
    object_: StockReportObject
    status: StockReportStatus
    """ pending: numbered and waiting to be sent; sending: sent, KRA's answer not yet received (resent with the same
    bytes, never renumbered); accepted: KRA answered 000; failed: KRA refused it (see failure); skipped: not
    reported (see skip_reason; it took no stock number). """
    kra_type: None | StockKRAType
    """ Null when the movement maps to no KRA type. """
    kra_type_label: None | str
    sar_no: int | None
    """ The control unit's stock movement number; null when skipped. """
    occurred_on: datetime.date
    """ The movement's date in Nairobi (KRA's ocrnDt). """
    movement_ids: list[str]
    """ The inventory movements this report covers (one today). """
    lines: list[StockReportLine]
    failure: None | StockReportFailure
    """ KRA's refusal, when failed. """
    skip_reason: None | StockSkipReason
    """ Why it was not reported, when skipped. """
    stock_master_status: StockReportStockMasterStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.stock_report_failure import StockReportFailure

        id = self.id

        object_: str = self.object_

        status: str = self.status

        kra_type: None | str
        if isinstance(self.kra_type, str):
            kra_type = self.kra_type
        else:
            kra_type = self.kra_type

        kra_type_label: None | str
        kra_type_label = self.kra_type_label

        sar_no: int | None
        sar_no = self.sar_no

        occurred_on = self.occurred_on.isoformat()

        movement_ids = self.movement_ids

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        failure: dict[str, Any] | None
        if isinstance(self.failure, StockReportFailure):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        skip_reason: None | str
        if isinstance(self.skip_reason, str):
            skip_reason = self.skip_reason
        else:
            skip_reason = self.skip_reason

        stock_master_status: str = self.stock_master_status

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "status": status,
                "kra_type": kra_type,
                "kra_type_label": kra_type_label,
                "sar_no": sar_no,
                "occurred_on": occurred_on,
                "movement_ids": movement_ids,
                "lines": lines,
                "failure": failure,
                "skip_reason": skip_reason,
                "stock_master_status": stock_master_status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.stock_report_failure import StockReportFailure
        from ..models.stock_report_line import StockReportLine

        d = dict(src_dict)
        id = d.pop("id")

        object_ = check_stock_report_object(d.pop("object"))

        status = check_stock_report_status(d.pop("status"))

        def _parse_kra_type(data: object) -> None | StockKRAType:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                kra_type_type_0 = check_stock_kra_type(data)

                return kra_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StockKRAType, data)

        kra_type = _parse_kra_type(d.pop("kra_type"))

        def _parse_kra_type_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        kra_type_label = _parse_kra_type_label(d.pop("kra_type_label"))

        def _parse_sar_no(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        sar_no = _parse_sar_no(d.pop("sar_no"))

        occurred_on = datetime.date.fromisoformat(d.pop("occurred_on"))

        movement_ids = cast(list[str], d.pop("movement_ids"))

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = StockReportLine.from_dict(lines_item_data)

            lines.append(lines_item)

        def _parse_failure(data: object) -> None | StockReportFailure:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = StockReportFailure.from_dict(data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StockReportFailure, data)

        failure = _parse_failure(d.pop("failure"))

        def _parse_skip_reason(data: object) -> None | StockSkipReason:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                skip_reason_type_0 = check_stock_skip_reason(data)

                return skip_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StockSkipReason, data)

        skip_reason = _parse_skip_reason(d.pop("skip_reason"))

        stock_master_status = check_stock_report_stock_master_status(
            d.pop("stock_master_status")
        )

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        stock_report = cls(
            id=id,
            object_=object_,
            status=status,
            kra_type=kra_type,
            kra_type_label=kra_type_label,
            sar_no=sar_no,
            occurred_on=occurred_on,
            movement_ids=movement_ids,
            lines=lines,
            failure=failure,
            skip_reason=skip_reason,
            stock_master_status=stock_master_status,
            created_at=created_at,
            updated_at=updated_at,
        )

        stock_report.additional_properties = d
        return stock_report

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
