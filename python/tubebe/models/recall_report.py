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

from ..models.recall_report_status import RecallReportStatus, check_recall_report_status

if TYPE_CHECKING:
    from ..models.recall_report_handling_units_item import RecallReportHandlingUnitsItem
    from ..models.recall_report_organisations_item import RecallReportOrganisationsItem
    from ..models.recall_report_others import RecallReportOthers
    from ..models.recall_report_progress import RecallReportProgress
    from ..models.recall_report_serials_item import RecallReportSerialsItem
    from ..models.recall_report_shipments_item import RecallReportShipmentsItem


T = TypeVar("T", bound="RecallReport")


@_attrs_define
class RecallReport:
    """Where a recalled batch went, for the brand owner that issued the recall. Organisations you traded the product with
    directly (an order of it, or a shipment of the batch between you, with its carrier) each have a row; everyone else
    who handled the batch appears only in the totals of others, never by name or reference.

    """

    object_: Literal["recall_report"]
    recall_id: str
    gtin: str
    batches: list[str]
    status: RecallReportStatus
    serials: list[RecallReportSerialsItem]
    """ The lot's serialised packs by state. """
    handling_units: list[RecallReportHandlingUnitsItem]
    """ The pallets and cases (SSCC) holding the lot's packs now, most packs first (at most 500). """
    shipments: list[RecallReportShipmentsItem]
    """ Shipments of the batches between you and your direct trading partners (others are counted in
    others.shipments). """
    organisations: list[RecallReportOrganisationsItem]
    """ Your direct trading partners that handled the batch, what each holds and has quarantined, and whether it
    acted. """
    others: RecallReportOthers
    """ Everyone else who handled the batch, as totals only. """
    progress: RecallReportProgress
    """ Across everyone who handled the batch. """
    generated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        recall_id = self.recall_id

        gtin = self.gtin

        batches = self.batches

        status: str = self.status

        serials = []
        for serials_item_data in self.serials:
            serials_item = serials_item_data.to_dict()
            serials.append(serials_item)

        handling_units = []
        for handling_units_item_data in self.handling_units:
            handling_units_item = handling_units_item_data.to_dict()
            handling_units.append(handling_units_item)

        shipments = []
        for shipments_item_data in self.shipments:
            shipments_item = shipments_item_data.to_dict()
            shipments.append(shipments_item)

        organisations = []
        for organisations_item_data in self.organisations:
            organisations_item = organisations_item_data.to_dict()
            organisations.append(organisations_item)

        others = self.others.to_dict()

        progress = self.progress.to_dict()

        generated_at = self.generated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "recall_id": recall_id,
                "gtin": gtin,
                "batches": batches,
                "status": status,
                "serials": serials,
                "handling_units": handling_units,
                "shipments": shipments,
                "organisations": organisations,
                "others": others,
                "progress": progress,
                "generated_at": generated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recall_report_handling_units_item import (
            RecallReportHandlingUnitsItem,
        )
        from ..models.recall_report_organisations_item import (
            RecallReportOrganisationsItem,
        )
        from ..models.recall_report_others import RecallReportOthers
        from ..models.recall_report_progress import (
            RecallReportProgress,
        )
        from ..models.recall_report_serials_item import (
            RecallReportSerialsItem,
        )
        from ..models.recall_report_shipments_item import (
            RecallReportShipmentsItem,
        )

        d = dict(src_dict)
        object_ = cast(Literal["recall_report"], d.pop("object"))
        if object_ != "recall_report":
            raise ValueError(
                f"object must match const 'recall_report', got '{object_}'"
            )

        recall_id = d.pop("recall_id")

        gtin = d.pop("gtin")

        batches = cast(list[str], d.pop("batches"))

        status = check_recall_report_status(d.pop("status"))

        serials = []
        _serials = d.pop("serials")
        for serials_item_data in _serials:
            serials_item = RecallReportSerialsItem.from_dict(serials_item_data)

            serials.append(serials_item)

        handling_units = []
        _handling_units = d.pop("handling_units")
        for handling_units_item_data in _handling_units:
            handling_units_item = RecallReportHandlingUnitsItem.from_dict(
                handling_units_item_data
            )

            handling_units.append(handling_units_item)

        shipments = []
        _shipments = d.pop("shipments")
        for shipments_item_data in _shipments:
            shipments_item = RecallReportShipmentsItem.from_dict(shipments_item_data)

            shipments.append(shipments_item)

        organisations = []
        _organisations = d.pop("organisations")
        for organisations_item_data in _organisations:
            organisations_item = RecallReportOrganisationsItem.from_dict(
                organisations_item_data
            )

            organisations.append(organisations_item)

        others = RecallReportOthers.from_dict(d.pop("others"))

        progress = RecallReportProgress.from_dict(d.pop("progress"))

        generated_at = datetime.datetime.fromisoformat(d.pop("generated_at"))

        recall_report = cls(
            object_=object_,
            recall_id=recall_id,
            gtin=gtin,
            batches=batches,
            status=status,
            serials=serials,
            handling_units=handling_units,
            shipments=shipments,
            organisations=organisations,
            others=others,
            progress=progress,
            generated_at=generated_at,
        )

        recall_report.additional_properties = d
        return recall_report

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
