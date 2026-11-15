# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.stock_import_create_reason import (
    StockImportCreateReason,
    check_stock_import_create_reason,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="StockImportCreate")


@_attrs_define
class StockImportCreate:
    """A CSV file of stock movements (the text, UTF-8; a leading byte-order mark is ignored) and its defaults."""

    csv: str
    """ The file: a header row, then up to 500 data rows. The request is at most 1 MiB. """
    import_id: str | Unset = UNSET
    """ Your ID for this file. Required without an operation_id column: data row n gets the operation_id
    <import_id>-<n>. Give each part of a split file its own. """
    location_id: str | Unset = UNSET
    """ The outlet of every row without a location_id of its own. """
    occurred_at: datetime.datetime | Unset = UNSET
    """ When the rows without an occurred_at happened (for a stocktake, when it was counted). Defaults to now. """
    reason: StockImportCreateReason | Unset = UNSET
    """ What the file is: the reason of every count row without a reason of its own (opening for opening balances,
    stocktake for a count). Rows with their own reason, and rows of another type, keep theirs. """

    def to_dict(self) -> dict[str, Any]:
        csv = self.csv

        import_id = self.import_id

        location_id = self.location_id

        occurred_at: str | Unset = UNSET
        if not isinstance(self.occurred_at, Unset):
            occurred_at = self.occurred_at.isoformat()

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "csv": csv,
            }
        )
        if import_id is not UNSET:
            field_dict["import_id"] = import_id
        if location_id is not UNSET:
            field_dict["location_id"] = location_id
        if occurred_at is not UNSET:
            field_dict["occurred_at"] = occurred_at
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        csv = d.pop("csv")

        import_id = d.pop("import_id", UNSET)

        location_id = d.pop("location_id", UNSET)

        _occurred_at = d.pop("occurred_at", UNSET)
        occurred_at: datetime.datetime | Unset
        if isinstance(_occurred_at, Unset):
            occurred_at = UNSET
        else:
            occurred_at = datetime.datetime.fromisoformat(_occurred_at)

        _reason = d.pop("reason", UNSET)
        reason: StockImportCreateReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_stock_import_create_reason(_reason)

        stock_import_create = cls(
            csv=csv,
            import_id=import_id,
            location_id=location_id,
            occurred_at=occurred_at,
            reason=reason,
        )

        return stock_import_create
