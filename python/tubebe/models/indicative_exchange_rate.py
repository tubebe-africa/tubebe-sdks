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
from typing_extensions import Self

T = TypeVar("T", bound="IndicativeExchangeRate")


@_attrs_define
class IndicativeExchangeRate:
    """The Central Bank of Kenya's indicative mean rate of a currency on a day (roadmap 20.26): KES per per_units units.
    Reference data, shown beside a document's own rate and labelled "indicative"; never the rate of an order or invoice,
    never stored on a trade, never used to convert an amount.

    """

    object_: Literal["indicative_exchange_rate"]
    currency: str
    quote_currency: Literal["KES"]
    mean_rate: str
    """ A decimal string: KES per per_units units of currency. """
    per_units: int
    """ The units mean_rate is for: 1, or 100 for the currencies CBK quotes per 100 (JPY). """
    rate_date: datetime.date
    """ The day CBK published it (the last business day on or before the date asked). """
    source: Literal["cbk"]
    label: Literal["indicative"]
    sample: bool
    """ true in the sandbox: a sample value, not a figure CBK published. """
    notice: str
    """ The words to show with it. """

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        currency = self.currency

        quote_currency = self.quote_currency

        mean_rate = self.mean_rate

        per_units = self.per_units

        rate_date = self.rate_date.isoformat()

        source = self.source

        label = self.label

        sample = self.sample

        notice = self.notice

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "currency": currency,
                "quote_currency": quote_currency,
                "mean_rate": mean_rate,
                "per_units": per_units,
                "rate_date": rate_date,
                "source": source,
                "label": label,
                "sample": sample,
                "notice": notice,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        object_ = cast(Literal["indicative_exchange_rate"], d.pop("object"))
        if object_ != "indicative_exchange_rate":
            raise ValueError(
                f"object must match const 'indicative_exchange_rate', got '{object_}'"
            )

        currency = d.pop("currency")

        quote_currency = cast(Literal["KES"], d.pop("quote_currency"))
        if quote_currency != "KES":
            raise ValueError(
                f"quote_currency must match const 'KES', got '{quote_currency}'"
            )

        mean_rate = d.pop("mean_rate")

        per_units = d.pop("per_units")

        rate_date = datetime.date.fromisoformat(d.pop("rate_date"))

        source = cast(Literal["cbk"], d.pop("source"))
        if source != "cbk":
            raise ValueError(f"source must match const 'cbk', got '{source}'")

        label = cast(Literal["indicative"], d.pop("label"))
        if label != "indicative":
            raise ValueError(f"label must match const 'indicative', got '{label}'")

        sample = d.pop("sample")

        notice = d.pop("notice")

        indicative_exchange_rate = cls(
            object_=object_,
            currency=currency,
            quote_currency=quote_currency,
            mean_rate=mean_rate,
            per_units=per_units,
            rate_date=rate_date,
            source=source,
            label=label,
            sample=sample,
            notice=notice,
        )

        return indicative_exchange_rate
