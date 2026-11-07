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
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.directory_party import DirectoryParty
    from ..models.risk_transfer import RiskTransfer
    from ..models.shared_consignment_cold_chain import SharedConsignmentColdChain
    from ..models.shared_consignment_consignment import SharedConsignmentConsignment
    from ..models.shared_consignment_credentials_item import (
        SharedConsignmentCredentialsItem,
    )
    from ..models.shared_consignment_documents_item import (
        SharedConsignmentDocumentsItem,
    )
    from ..models.shared_consignment_live import SharedConsignmentLive
    from ..models.shared_consignment_transformations_item import (
        SharedConsignmentTransformationsItem,
    )
    from ..models.shared_lot import SharedLot
    from ..models.shared_timeline_entry import SharedTimelineEntry
    from ..models.shared_under_2 import SharedUnder2


T = TypeVar("T", bound="SharedConsignment")


@_attrs_define
class SharedConsignment:
    """A consignment as its buyer sees it under shared access (a fixed list): the consignment, the exporter by business
    name and Trade Address, the lots with their origin (county and country), genealogy and timeline, document
    references, the exporter's credentials, and the cold-chain record and live status as the share's packages allow.

    """

    object_: Literal["shared_consignment"]
    shared_under: SharedUnder2
    as_of: datetime.datetime
    consignment: SharedConsignmentConsignment
    exporter: DirectoryParty
    """ An organisation as a shared view shows it: registered business name and Trade Address only (directory data).
    A sole trader's name is withheld (name_withheld true). """
    lots: list[SharedLot]
    transformations: list[SharedConsignmentTransformationsItem]
    timeline: list[SharedTimelineEntry]
    credentials: list[SharedConsignmentCredentialsItem]
    documents: list[SharedConsignmentDocumentsItem] | Unset = UNSET
    cold_chain: SharedConsignmentColdChain | Unset = UNSET
    live: SharedConsignmentLive | Unset = UNSET
    risk_transfer: RiskTransfer | Unset = UNSET
    """ Where risk passes from the exporter to the buyer under the consignment's Incoterm (ICC Incoterms 2020),
    derived at read time from the Incoterm and the timeline, never entered: the timeline event that shows it carries
    risk_transfer true. Information only: it changes no custodian, owner, status or alert. pending until that event
    is recorded; steps (and at, a port of the consignment) say which events can show it. """

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        shared_under = self.shared_under.to_dict()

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

        field_dict.update(
            {
                "object": object_,
                "shared_under": shared_under,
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
        from ..models.directory_party import DirectoryParty
        from ..models.risk_transfer import RiskTransfer
        from ..models.shared_consignment_cold_chain import (
            SharedConsignmentColdChain,
        )
        from ..models.shared_consignment_consignment import (
            SharedConsignmentConsignment,
        )
        from ..models.shared_consignment_credentials_item import (
            SharedConsignmentCredentialsItem,
        )
        from ..models.shared_consignment_documents_item import (
            SharedConsignmentDocumentsItem,
        )
        from ..models.shared_consignment_live import (
            SharedConsignmentLive,
        )
        from ..models.shared_consignment_transformations_item import (
            SharedConsignmentTransformationsItem,
        )
        from ..models.shared_lot import SharedLot
        from ..models.shared_timeline_entry import SharedTimelineEntry
        from ..models.shared_under_2 import SharedUnder2

        d = dict(src_dict)
        object_ = cast(Literal["shared_consignment"], d.pop("object"))
        if object_ != "shared_consignment":
            raise ValueError(
                f"object must match const 'shared_consignment', got '{object_}'"
            )

        shared_under = SharedUnder2.from_dict(d.pop("shared_under"))

        as_of = datetime.datetime.fromisoformat(d.pop("as_of"))

        consignment = SharedConsignmentConsignment.from_dict(d.pop("consignment"))

        exporter = DirectoryParty.from_dict(d.pop("exporter"))

        lots = []
        _lots = d.pop("lots")
        for lots_item_data in _lots:
            lots_item = SharedLot.from_dict(lots_item_data)

            lots.append(lots_item)

        transformations = []
        _transformations = d.pop("transformations")
        for transformations_item_data in _transformations:
            transformations_item = SharedConsignmentTransformationsItem.from_dict(
                transformations_item_data
            )

            transformations.append(transformations_item)

        timeline = []
        _timeline = d.pop("timeline")
        for timeline_item_data in _timeline:
            timeline_item = SharedTimelineEntry.from_dict(timeline_item_data)

            timeline.append(timeline_item)

        credentials = []
        _credentials = d.pop("credentials")
        for credentials_item_data in _credentials:
            credentials_item = SharedConsignmentCredentialsItem.from_dict(
                credentials_item_data
            )

            credentials.append(credentials_item)

        _documents = d.pop("documents", UNSET)
        documents: list[SharedConsignmentDocumentsItem] | Unset = UNSET
        if _documents is not UNSET:
            documents = []
            for documents_item_data in _documents:
                documents_item = SharedConsignmentDocumentsItem.from_dict(
                    documents_item_data
                )

                documents.append(documents_item)

        _cold_chain = d.pop("cold_chain", UNSET)
        cold_chain: SharedConsignmentColdChain | Unset
        if isinstance(_cold_chain, Unset):
            cold_chain = UNSET
        else:
            cold_chain = SharedConsignmentColdChain.from_dict(_cold_chain)

        _live = d.pop("live", UNSET)
        live: SharedConsignmentLive | Unset
        if isinstance(_live, Unset):
            live = UNSET
        else:
            live = SharedConsignmentLive.from_dict(_live)

        _risk_transfer = d.pop("risk_transfer", UNSET)
        risk_transfer: RiskTransfer | Unset
        if isinstance(_risk_transfer, Unset):
            risk_transfer = UNSET
        else:
            risk_transfer = RiskTransfer.from_dict(_risk_transfer)

        shared_consignment = cls(
            object_=object_,
            shared_under=shared_under,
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

        return shared_consignment
