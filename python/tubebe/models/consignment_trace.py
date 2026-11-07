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

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.consignment_trace_cold_chain import ConsignmentTraceColdChain
    from ..models.consignment_trace_consignment import ConsignmentTraceConsignment
    from ..models.consignment_trace_credentials_item import (
        ConsignmentTraceCredentialsItem,
    )
    from ..models.consignment_trace_documents_item import ConsignmentTraceDocumentsItem
    from ..models.consignment_trace_exporter import ConsignmentTraceExporter
    from ..models.consignment_trace_live import ConsignmentTraceLive
    from ..models.consignment_trace_lots_item import ConsignmentTraceLotsItem
    from ..models.consignment_trace_timeline_item import ConsignmentTraceTimelineItem
    from ..models.consignment_trace_transformations_item import (
        ConsignmentTraceTransformationsItem,
    )
    from ..models.risk_transfer import RiskTransfer


T = TypeVar("T", bound="ConsignmentTrace")


@_attrs_define
class ConsignmentTrace:
    """The exporter's own trace of a consignment: the lots and their upstream genealogy to the origins, the timeline of
    stored and derived events (harvests, transformations, the legs' dispatches and deliveries, port steps, device
    associations, cold-chain alerts), documents, the exporter's credentials, the cold-chain summary and the live view.

    """

    object_: Literal["consignment_trace"]
    as_of: datetime.datetime
    consignment: ConsignmentTraceConsignment
    exporter: ConsignmentTraceExporter
    lots: list[ConsignmentTraceLotsItem]
    transformations: list[ConsignmentTraceTransformationsItem]
    timeline: list[ConsignmentTraceTimelineItem]
    credentials: list[ConsignmentTraceCredentialsItem]
    documents: list[ConsignmentTraceDocumentsItem] | Unset = UNSET
    cold_chain: ConsignmentTraceColdChain | Unset = UNSET
    live: ConsignmentTraceLive | Unset = UNSET
    risk_transfer: RiskTransfer | Unset = UNSET
    """ Where risk passes from the exporter to the buyer under the consignment's Incoterm (ICC Incoterms 2020),
    derived at read time from the Incoterm and the timeline, never entered: the timeline event that shows it carries
    risk_transfer true. Information only: it changes no custodian, owner, status or alert. pending until that event
    is recorded; steps (and at, a port of the consignment) say which events can show it. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        as_of = self.as_of.isoformat()

        consignment = self.consignment.to_dict()

        exporter = self.exporter.to_dict()

        lots = []
        for lots_item_data in self.lots:
            lots_item = lots_item_data.to_dict()
            lots.append(lots_item)

        transformations = []
        for transformations_item_data in self.transformations:
            transformations_item = transformations_item_data.to_dict()
            transformations.append(transformations_item)

        timeline = []
        for timeline_item_data in self.timeline:
            timeline_item = timeline_item_data.to_dict()
            timeline.append(timeline_item)

        credentials = []
        for credentials_item_data in self.credentials:
            credentials_item = credentials_item_data.to_dict()
            credentials.append(credentials_item)

        documents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.documents, Unset):
            documents = []
            for documents_item_data in self.documents:
                documents_item = documents_item_data.to_dict()
                documents.append(documents_item)

        cold_chain: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cold_chain, Unset):
            cold_chain = self.cold_chain.to_dict()

        live: dict[str, Any] | Unset = UNSET
        if not isinstance(self.live, Unset):
            live = self.live.to_dict()

        risk_transfer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.risk_transfer, Unset):
            risk_transfer = self.risk_transfer.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "as_of": as_of,
                "consignment": consignment,
                "exporter": exporter,
                "lots": lots,
                "transformations": transformations,
                "timeline": timeline,
                "credentials": credentials,
            }
        )
        if documents is not UNSET:
            field_dict["documents"] = documents
        if cold_chain is not UNSET:
            field_dict["cold_chain"] = cold_chain
        if live is not UNSET:
            field_dict["live"] = live
        if risk_transfer is not UNSET:
            field_dict["risk_transfer"] = risk_transfer

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.consignment_trace_cold_chain import (
            ConsignmentTraceColdChain,
        )
        from ..models.consignment_trace_consignment import (
            ConsignmentTraceConsignment,
        )
        from ..models.consignment_trace_credentials_item import (
            ConsignmentTraceCredentialsItem,
        )
        from ..models.consignment_trace_documents_item import (
            ConsignmentTraceDocumentsItem,
        )
        from ..models.consignment_trace_exporter import (
            ConsignmentTraceExporter,
        )
        from ..models.consignment_trace_live import (
            ConsignmentTraceLive,
        )
        from ..models.consignment_trace_lots_item import (
            ConsignmentTraceLotsItem,
        )
        from ..models.consignment_trace_timeline_item import (
            ConsignmentTraceTimelineItem,
        )
        from ..models.consignment_trace_transformations_item import (
            ConsignmentTraceTransformationsItem,
        )
        from ..models.risk_transfer import RiskTransfer

        d = dict(src_dict)
        object_ = cast(Literal["consignment_trace"], d.pop("object"))
        if object_ != "consignment_trace":
            raise ValueError(
                f"object must match const 'consignment_trace', got '{object_}'"
            )

        as_of = datetime.datetime.fromisoformat(d.pop("as_of"))

        consignment = ConsignmentTraceConsignment.from_dict(d.pop("consignment"))

        exporter = ConsignmentTraceExporter.from_dict(d.pop("exporter"))

        lots = []
        _lots = d.pop("lots")
        for lots_item_data in _lots:
            lots_item = ConsignmentTraceLotsItem.from_dict(lots_item_data)

            lots.append(lots_item)

        transformations = []
        _transformations = d.pop("transformations")
        for transformations_item_data in _transformations:
            transformations_item = ConsignmentTraceTransformationsItem.from_dict(
                transformations_item_data
            )

            transformations.append(transformations_item)

        timeline = []
        _timeline = d.pop("timeline")
        for timeline_item_data in _timeline:
            timeline_item = ConsignmentTraceTimelineItem.from_dict(timeline_item_data)

            timeline.append(timeline_item)

        credentials = []
        _credentials = d.pop("credentials")
        for credentials_item_data in _credentials:
            credentials_item = ConsignmentTraceCredentialsItem.from_dict(
                credentials_item_data
            )

            credentials.append(credentials_item)

        _documents = d.pop("documents", UNSET)
        documents: list[ConsignmentTraceDocumentsItem] | Unset = UNSET
        if _documents is not UNSET:
            documents = []
            for documents_item_data in _documents:
                documents_item = ConsignmentTraceDocumentsItem.from_dict(
                    documents_item_data
                )

                documents.append(documents_item)

        _cold_chain = d.pop("cold_chain", UNSET)
        cold_chain: ConsignmentTraceColdChain | Unset
        if isinstance(_cold_chain, Unset):
            cold_chain = UNSET
        else:
            cold_chain = ConsignmentTraceColdChain.from_dict(_cold_chain)

        _live = d.pop("live", UNSET)
        live: ConsignmentTraceLive | Unset
        if isinstance(_live, Unset):
            live = UNSET
        else:
            live = ConsignmentTraceLive.from_dict(_live)

        _risk_transfer = d.pop("risk_transfer", UNSET)
        risk_transfer: RiskTransfer | Unset
        if isinstance(_risk_transfer, Unset):
            risk_transfer = UNSET
        else:
            risk_transfer = RiskTransfer.from_dict(_risk_transfer)

        consignment_trace = cls(
            object_=object_,
            as_of=as_of,
            consignment=consignment,
            exporter=exporter,
            lots=lots,
            transformations=transformations,
            timeline=timeline,
            credentials=credentials,
            documents=documents,
            cold_chain=cold_chain,
            live=live,
            risk_transfer=risk_transfer,
        )

        consignment_trace.additional_properties = d
        return consignment_trace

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
