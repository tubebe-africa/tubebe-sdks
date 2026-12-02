# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.quote_link_api_access_items_item import QuoteLinkAPIAccessItemsItem
    from ..models.quote_link_api_access_rate_limit_type_0 import (
        QuoteLinkAPIAccessRateLimitType0,
    )


T = TypeVar("T", bound="QuoteLinkAPIAccess")


@_attrs_define
class QuoteLinkAPIAccess:
    version: str
    """ The wording's version, for example api-access-2026-11-30. """
    effective_from: datetime.date
    """ The day this wording took effect. """
    items: list[QuoteLinkAPIAccessItemsItem]
    """ The statements, in order: included, sandbox, production_keys, rate_limit (when the server states one), sdks,
    not_available. """
    rate_limit: None | QuoteLinkAPIAccessRateLimitType0
    """ The per-key rate limit the API applies by default; null when the server states none. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.quote_link_api_access_rate_limit_type_0 import (
            QuoteLinkAPIAccessRateLimitType0,
        )

        version = self.version

        effective_from = self.effective_from.isoformat()

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        rate_limit: dict[str, Any] | None
        if isinstance(self.rate_limit, QuoteLinkAPIAccessRateLimitType0):
            rate_limit = self.rate_limit.to_dict()
        else:
            rate_limit = self.rate_limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "effective_from": effective_from,
                "items": items,
                "rate_limit": rate_limit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.quote_link_api_access_items_item import (
            QuoteLinkAPIAccessItemsItem,
        )
        from ..models.quote_link_api_access_rate_limit_type_0 import (
            QuoteLinkAPIAccessRateLimitType0,
        )

        d = dict(src_dict)
        version = d.pop("version")

        effective_from = datetime.date.fromisoformat(d.pop("effective_from"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = QuoteLinkAPIAccessItemsItem.from_dict(items_item_data)

            items.append(items_item)

        def _parse_rate_limit(data: object) -> None | QuoteLinkAPIAccessRateLimitType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rate_limit_type_0 = QuoteLinkAPIAccessRateLimitType0.from_dict(data)

                return rate_limit_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | QuoteLinkAPIAccessRateLimitType0, data)

        rate_limit = _parse_rate_limit(d.pop("rate_limit"))

        quote_link_api_access = cls(
            version=version,
            effective_from=effective_from,
            items=items,
            rate_limit=rate_limit,
        )

        quote_link_api_access.additional_properties = d
        return quote_link_api_access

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
