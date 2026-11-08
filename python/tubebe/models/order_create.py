# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_fields import CustomFields
    from ..models.incoterm import Incoterm
    from ..models.metadata import Metadata
    from ..models.order_create_lines_item import OrderCreateLinesItem
    from ..models.source_values_input import SourceValuesInput


T = TypeVar("T", bound="OrderCreate")


@_attrs_define
class OrderCreate:
    supplier_id: str
    """ Supplier organisation ID; resolve a Trade Address first if you only have that. """
    lines: list[OrderCreateLinesItem]
    currency: str
    number: str | Unset = UNSET
    ship_to_location_id: str | Unset = UNSET
    requested_delivery_date: datetime.date | Unset = UNSET
    incoterm: Incoterm | Unset = UNSET
    """ An Incoterms® 2020 rule with its named place (international_trade_terms_enabled; off, a request that carries
    one is refused with 422 unknown_field). Information on the trade: Tubebe never changes a custodian, an owner, a
    price or a payment because of it. On a consignment the trace shows where risk passes under it (risk_transfer).
    """
    exchange_rate: str | Unset = UNSET
    """ International trade terms (international_trade_terms_enabled; off: 422 unknown_field): KES per one unit of
    currency, with exchange_rate_date (422 exchange_rate_and_date_together). Not for a KES order (422 not_for_kes).
    Shown with the order; nothing is converted. """
    exchange_rate_date: datetime.date | Unset = UNSET
    custom_fields: CustomFields | Unset = UNSET
    """ Namespaced custom fields (`<namespace>.<field>`), typed and validated against the organisation's
    definitions. """
    metadata: Metadata | Unset = UNSET
    """ Up to 50 caller-defined string pairs for your own references. Never interpreted by Tubebe. """
    source_values: SourceValuesInput | Unset = UNSET
    """ What the source system said, sent by a connector beside the canonical fields. Needs the Tubebe-Connection
    header naming the connection that relays it (422 needs_tubebe_connection); while connector_kit_enabled is off
    for your organisation it is refused as unknown_field. At least one value (at_least_one_value). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        supplier_id = self.supplier_id

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        currency = self.currency

        number = self.number

        ship_to_location_id = self.ship_to_location_id

        requested_delivery_date: str | Unset = UNSET
        if not isinstance(self.requested_delivery_date, Unset):
            requested_delivery_date = self.requested_delivery_date.isoformat()

        incoterm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.incoterm, Unset):
            incoterm = self.incoterm.to_dict()

        exchange_rate = self.exchange_rate

        exchange_rate_date: str | Unset = UNSET
        if not isinstance(self.exchange_rate_date, Unset):
            exchange_rate_date = self.exchange_rate_date.isoformat()

        custom_fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_fields, Unset):
            custom_fields = self.custom_fields.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        source_values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_values, Unset):
            source_values = self.source_values.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "supplier_id": supplier_id,
                "lines": lines,
                "currency": currency,
            }
        )
        if number is not UNSET:
            field_dict["number"] = number
        if ship_to_location_id is not UNSET:
            field_dict["ship_to_location_id"] = ship_to_location_id
        if requested_delivery_date is not UNSET:
            field_dict["requested_delivery_date"] = requested_delivery_date
        if incoterm is not UNSET:
            field_dict["incoterm"] = incoterm
        if exchange_rate is not UNSET:
            field_dict["exchange_rate"] = exchange_rate
        if exchange_rate_date is not UNSET:
            field_dict["exchange_rate_date"] = exchange_rate_date
        if custom_fields is not UNSET:
            field_dict["custom_fields"] = custom_fields
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if source_values is not UNSET:
            field_dict["source_values"] = source_values

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custom_fields import CustomFields
        from ..models.incoterm import Incoterm
        from ..models.metadata import Metadata
        from ..models.order_create_lines_item import (
            OrderCreateLinesItem,
        )
        from ..models.source_values_input import SourceValuesInput

        d = dict(src_dict)
        supplier_id = d.pop("supplier_id")

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = OrderCreateLinesItem.from_dict(lines_item_data)

            lines.append(lines_item)

        currency = d.pop("currency")

        number = d.pop("number", UNSET)

        ship_to_location_id = d.pop("ship_to_location_id", UNSET)

        _requested_delivery_date = d.pop("requested_delivery_date", UNSET)
        requested_delivery_date: datetime.date | Unset
        if isinstance(_requested_delivery_date, Unset):
            requested_delivery_date = UNSET
        else:
            requested_delivery_date = datetime.date.fromisoformat(
                _requested_delivery_date
            )

        _incoterm = d.pop("incoterm", UNSET)
        incoterm: Incoterm | Unset
        if isinstance(_incoterm, Unset):
            incoterm = UNSET
        else:
            incoterm = Incoterm.from_dict(_incoterm)

        exchange_rate = d.pop("exchange_rate", UNSET)

        _exchange_rate_date = d.pop("exchange_rate_date", UNSET)
        exchange_rate_date: datetime.date | Unset
        if isinstance(_exchange_rate_date, Unset):
            exchange_rate_date = UNSET
        else:
            exchange_rate_date = datetime.date.fromisoformat(_exchange_rate_date)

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

        _source_values = d.pop("source_values", UNSET)
        source_values: SourceValuesInput | Unset
        if isinstance(_source_values, Unset):
            source_values = UNSET
        else:
            source_values = SourceValuesInput.from_dict(_source_values)

        order_create = cls(
            supplier_id=supplier_id,
            lines=lines,
            currency=currency,
            number=number,
            ship_to_location_id=ship_to_location_id,
            requested_delivery_date=requested_delivery_date,
            incoterm=incoterm,
            exchange_rate=exchange_rate,
            exchange_rate_date=exchange_rate_date,
            custom_fields=custom_fields,
            metadata=metadata,
            source_values=source_values,
        )

        order_create.additional_properties = d
        return order_create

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
