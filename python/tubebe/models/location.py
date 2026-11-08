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

from ..models.location_kind import LocationKind, check_location_kind
from ..models.location_stock_of_record import (
    LocationStockOfRecord,
    check_location_stock_of_record,
)
from ..models.location_stock_of_record_status import (
    LocationStockOfRecordStatus,
    check_location_stock_of_record_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_fields import CustomFields
    from ..models.geo_point import GeoPoint
    from ..models.location_stock_sync import LocationStockSync
    from ..models.metadata import Metadata
    from ..models.postal_address import PostalAddress
    from ..models.stock_of_record_config import StockOfRecordConfig


T = TypeVar("T", bound="Location")


@_attrs_define
class Location:
    id: str
    object_: Literal["location"]
    organization_id: str
    name: str
    kind: LocationKind
    created_at: datetime.datetime
    gln: str | Unset = UNSET
    address: PostalAddress | Unset = UNSET
    geo: GeoPoint | Unset = UNSET
    kra_branch_id: str | Unset = UNSET
    """ KRA eTIMS branch ID (bhfId); 00 is the head office. """
    time_zone: str | Unset = UNSET
    """ IANA time zone name. Default Africa/Nairobi. """
    trade_address: str | Unset = UNSET
    """ Location Trade Address, e.g. acme.nbi-dc@tubebe. """
    custom_fields: CustomFields | Unset = UNSET
    """ Namespaced custom fields (`<namespace>.<field>`), typed and validated against the organisation's
    definitions. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    stock_of_record: LocationStockOfRecord | Unset = UNSET
    """ Which ledger is authoritative for this outlet's stock: tubebe (the default) or external (the system of the
    connection in stock_of_record_config). Set only by a stock-authority switch (POST
    /locations/{location_id}/stock-authority-switches), never by an edit (PATCH answers 422 read_only), and never
    inferred from a connection existing. Your organisation's only; absent for anyone else. Shown while
    connector_kit_enabled is on for your organisation, and always for an external outlet. """
    stock_of_record_status: LocationStockOfRecordStatus | Unset = UNSET
    """ switching: a stock-authority switch is in progress; stock writes and reservations at the outlet are refused
    until it is completed or aborted. """
    stock_of_record_config: None | StockOfRecordConfig | Unset = UNSET
    stock_sync: LocationStockSync | Unset = UNSET
    """ How fresh an external outlet's balances are (present only when its stock of record is external). Stale
    balances are never shown as available stock. """
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.stock_of_record_config import StockOfRecordConfig

        id = self.id

        object_ = self.object_

        organization_id = self.organization_id

        name = self.name

        kind: str = self.kind

        created_at = self.created_at.isoformat()

        gln = self.gln

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        geo: dict[str, Any] | Unset = UNSET
        if not isinstance(self.geo, Unset):
            geo = self.geo.to_dict()

        kra_branch_id = self.kra_branch_id

        time_zone = self.time_zone

        trade_address = self.trade_address

        custom_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = self.custom_fields.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        stock_of_record: str | Unset = UNSET
        if not isinstance(self.stock_of_record, Unset):
            stock_of_record = self.stock_of_record

        stock_of_record_status: str | Unset = UNSET
        if not isinstance(self.stock_of_record_status, Unset):
            stock_of_record_status = self.stock_of_record_status

        stock_of_record_config: dict[str, Any] | None | Unset
        if isinstance(self.stock_of_record_config, Unset):
            stock_of_record_config = UNSET
        elif isinstance(self.stock_of_record_config, StockOfRecordConfig):
            stock_of_record_config = self.stock_of_record_config.to_dict()
        else:
            stock_of_record_config = self.stock_of_record_config

        stock_sync: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stock_sync, Unset):
            stock_sync = self.stock_sync.to_dict()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "organization_id": organization_id,
                "name": name,
                "kind": kind,
                "created_at": created_at,
            }
        )
        if gln is not UNSET:
            field_dict["gln"] = gln
        if address is not UNSET:
            field_dict["address"] = address
        if geo is not UNSET:
            field_dict["geo"] = geo
        if kra_branch_id is not UNSET:
            field_dict["kra_branch_id"] = kra_branch_id
        if time_zone is not UNSET:
            field_dict["time_zone"] = time_zone
        if trade_address is not UNSET:
            field_dict["trade_address"] = trade_address
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if stock_of_record is not UNSET:
            field_dict["stock_of_record"] = stock_of_record
        if stock_of_record_status is not UNSET:
            field_dict["stock_of_record_status"] = stock_of_record_status
        if stock_of_record_config is not UNSET:
            field_dict["stock_of_record_config"] = stock_of_record_config
        if stock_sync is not UNSET:
            field_dict["stock_sync"] = stock_sync
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custom_fields import CustomFields
        from ..models.geo_point import GeoPoint
        from ..models.location_stock_sync import LocationStockSync
        from ..models.metadata import Metadata
        from ..models.postal_address import PostalAddress
        from ..models.stock_of_record_config import StockOfRecordConfig

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["location"], d.pop("object"))
        if object_ != "location":
            raise ValueError(f"object must match const 'location', got '{object_}'")

        organization_id = d.pop("organization_id")

        name = d.pop("name")

        kind = check_location_kind(d.pop("kind"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        gln = d.pop("gln", UNSET)

        _address = d.pop("address", UNSET)
        address: PostalAddress | Unset
        if isinstance(_address, Unset):
            address = UNSET
        else:
            address = PostalAddress.from_dict(_address)

        _geo = d.pop("geo", UNSET)
        geo: GeoPoint | Unset
        if isinstance(_geo, Unset):
            geo = UNSET
        else:
            geo = GeoPoint.from_dict(_geo)

        kra_branch_id = d.pop("kra_branch_id", UNSET)

        time_zone = d.pop("time_zone", UNSET)

        trade_address = d.pop("trade_address", UNSET)

        _custom_fields = d.pop("custom_fields", UNSET)
        custom_fields: CustomFields | Unset
        if isinstance(_custom_fields, Unset):
            custom_fields = UNSET
        else:
            custom_fields = CustomFields.from_dict(_custom_fields)

        _metadata = d.pop("metadata", UNSET)
        metadata: Metadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = Metadata.from_dict(_metadata)

        _stock_of_record = d.pop("stock_of_record", UNSET)
        stock_of_record: LocationStockOfRecord | Unset
        if isinstance(_stock_of_record, Unset):
            stock_of_record = UNSET
        else:
            stock_of_record = check_location_stock_of_record(_stock_of_record)

        _stock_of_record_status = d.pop("stock_of_record_status", UNSET)
        stock_of_record_status: LocationStockOfRecordStatus | Unset
        if isinstance(_stock_of_record_status, Unset):
            stock_of_record_status = UNSET
        else:
            stock_of_record_status = check_location_stock_of_record_status(
                _stock_of_record_status
            )

        def _parse_stock_of_record_config(
            data: object,
        ) -> None | StockOfRecordConfig | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                stock_of_record_config_type_0 = StockOfRecordConfig.from_dict(data)

                return stock_of_record_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StockOfRecordConfig | Unset, data)

        stock_of_record_config = _parse_stock_of_record_config(
            d.pop("stock_of_record_config", UNSET)
        )

        _stock_sync = d.pop("stock_sync", UNSET)
        stock_sync: LocationStockSync | Unset
        if isinstance(_stock_sync, Unset):
            stock_sync = UNSET
        else:
            stock_sync = LocationStockSync.from_dict(_stock_sync)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        location = cls(
            id=id,
            object_=object_,
            organization_id=organization_id,
            name=name,
            kind=kind,
            created_at=created_at,
            gln=gln,
            address=address,
            geo=geo,
            kra_branch_id=kra_branch_id,
            time_zone=time_zone,
            trade_address=trade_address,
            custom_fields=custom_fields,
            metadata=metadata,
            stock_of_record=stock_of_record,
            stock_of_record_status=stock_of_record_status,
            stock_of_record_config=stock_of_record_config,
            stock_sync=stock_sync,
            updated_at=updated_at,
        )

        location.additional_properties = d
        return location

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
