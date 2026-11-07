# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.partner_channel_capabilities_pipeline_band import (
    PartnerChannelCapabilitiesPipelineBand,
    check_partner_channel_capabilities_pipeline_band,
)
from ..models.partner_channel_capabilities_reach_band import (
    PartnerChannelCapabilitiesReachBand,
    check_partner_channel_capabilities_reach_band,
)
from ..models.partner_customer_segment import (
    PartnerCustomerSegment,
    check_partner_customer_segment,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerChannelCapabilities")


@_attrs_define
class PartnerChannelCapabilities:
    customer_segments: list[PartnerCustomerSegment] | Unset = UNSET
    reach_band: PartnerChannelCapabilitiesReachBand | Unset = UNSET
    """ Resellers or agents reached. """
    countries: list[str] | Unset = UNSET
    deployment_training: bool | Unset = UNSET
    pipeline_band: PartnerChannelCapabilitiesPipelineBand | Unset = UNSET
    """ Estimated prospects. """

    def to_dict(self) -> dict[str, Any]:
        customer_segments: list[str] | Unset = UNSET
        if not isinstance(self.customer_segments, Unset):
            customer_segments = []
            for customer_segments_item_data in self.customer_segments:
                customer_segments_item: str = customer_segments_item_data
                customer_segments.append(customer_segments_item)

        reach_band: str | Unset = UNSET
        if not isinstance(self.reach_band, Unset):
            reach_band = self.reach_band

        countries: list[str] | Unset = UNSET
        if not isinstance(self.countries, Unset):
            countries = self.countries

        deployment_training = self.deployment_training

        pipeline_band: str | Unset = UNSET
        if not isinstance(self.pipeline_band, Unset):
            pipeline_band = self.pipeline_band

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if customer_segments is not UNSET:
            field_dict["customer_segments"] = customer_segments
        if reach_band is not UNSET:
            field_dict["reach_band"] = reach_band
        if countries is not UNSET:
            field_dict["countries"] = countries
        if deployment_training is not UNSET:
            field_dict["deployment_training"] = deployment_training
        if pipeline_band is not UNSET:
            field_dict["pipeline_band"] = pipeline_band

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _customer_segments = d.pop("customer_segments", UNSET)
        customer_segments: list[PartnerCustomerSegment] | Unset = UNSET
        if _customer_segments is not UNSET:
            customer_segments = []
            for customer_segments_item_data in _customer_segments:
                customer_segments_item = check_partner_customer_segment(
                    customer_segments_item_data
                )

                customer_segments.append(customer_segments_item)

        _reach_band = d.pop("reach_band", UNSET)
        reach_band: PartnerChannelCapabilitiesReachBand | Unset
        if isinstance(_reach_band, Unset):
            reach_band = UNSET
        else:
            reach_band = check_partner_channel_capabilities_reach_band(_reach_band)

        countries = cast(list[str], d.pop("countries", UNSET))

        deployment_training = d.pop("deployment_training", UNSET)

        _pipeline_band = d.pop("pipeline_band", UNSET)
        pipeline_band: PartnerChannelCapabilitiesPipelineBand | Unset
        if isinstance(_pipeline_band, Unset):
            pipeline_band = UNSET
        else:
            pipeline_band = check_partner_channel_capabilities_pipeline_band(
                _pipeline_band
            )

        partner_channel_capabilities = cls(
            customer_segments=customer_segments,
            reach_band=reach_band,
            countries=countries,
            deployment_training=deployment_training,
            pipeline_band=pipeline_band,
        )

        return partner_channel_capabilities
