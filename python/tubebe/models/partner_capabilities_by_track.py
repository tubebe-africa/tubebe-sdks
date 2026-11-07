# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.partner_channel_capabilities import PartnerChannelCapabilities
    from ..models.partner_finance_capabilities import PartnerFinanceCapabilities
    from ..models.partner_hardware_capabilities import PartnerHardwareCapabilities
    from ..models.partner_integration_capabilities import PartnerIntegrationCapabilities
    from ..models.partner_logistics_capabilities import PartnerLogisticsCapabilities
    from ..models.partner_payments_capabilities import PartnerPaymentsCapabilities
    from ..models.partner_software_capabilities import PartnerSoftwareCapabilities


T = TypeVar("T", bound="PartnerCapabilitiesByTrack")


@_attrs_define
class PartnerCapabilitiesByTrack:
    """One section per partner type of the framework's table. A section is accepted only when a matching track or category
    was chosen (software: build, isv, developer; hardware: supply_technology, hardware; integration: integrate,
    integrator, msp, consultant; payments: power_transactions, payment_provider, fintech; finance_insurance:
    power_transactions, bank_lender, insurer; logistics_technology: supply_technology, logistics_technology; channel:
    grow_network, channel_distribution); otherwise 422 not_selected. Never licence documents, customer-level data or
    secrets: those belong to secure diligence after review.

    """

    software: PartnerSoftwareCapabilities | Unset = UNSET
    hardware: PartnerHardwareCapabilities | Unset = UNSET
    integration: PartnerIntegrationCapabilities | Unset = UNSET
    payments: PartnerPaymentsCapabilities | Unset = UNSET
    """ Licence evidence is never sent here; it is requested in secure diligence after review. """
    finance_insurance: PartnerFinanceCapabilities | Unset = UNSET
    """ Never customer-level financial data. """
    logistics_technology: PartnerLogisticsCapabilities | Unset = UNSET
    channel: PartnerChannelCapabilities | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        software: dict[str, Any] | Unset = UNSET
        if not isinstance(self.software, Unset):
            software = self.software.to_dict()

        hardware: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hardware, Unset):
            hardware = self.hardware.to_dict()

        integration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.integration, Unset):
            integration = self.integration.to_dict()

        payments: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payments, Unset):
            payments = self.payments.to_dict()

        finance_insurance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.finance_insurance, Unset):
            finance_insurance = self.finance_insurance.to_dict()

        logistics_technology: dict[str, Any] | Unset = UNSET
        if not isinstance(self.logistics_technology, Unset):
            logistics_technology = self.logistics_technology.to_dict()

        channel: dict[str, Any] | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if software is not UNSET:
            field_dict["software"] = software
        if hardware is not UNSET:
            field_dict["hardware"] = hardware
        if integration is not UNSET:
            field_dict["integration"] = integration
        if payments is not UNSET:
            field_dict["payments"] = payments
        if finance_insurance is not UNSET:
            field_dict["finance_insurance"] = finance_insurance
        if logistics_technology is not UNSET:
            field_dict["logistics_technology"] = logistics_technology
        if channel is not UNSET:
            field_dict["channel"] = channel

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.partner_channel_capabilities import (
            PartnerChannelCapabilities,
        )
        from ..models.partner_finance_capabilities import (
            PartnerFinanceCapabilities,
        )
        from ..models.partner_hardware_capabilities import (
            PartnerHardwareCapabilities,
        )
        from ..models.partner_integration_capabilities import (
            PartnerIntegrationCapabilities,
        )
        from ..models.partner_logistics_capabilities import (
            PartnerLogisticsCapabilities,
        )
        from ..models.partner_payments_capabilities import (
            PartnerPaymentsCapabilities,
        )
        from ..models.partner_software_capabilities import (
            PartnerSoftwareCapabilities,
        )

        d = dict(src_dict)
        _software = d.pop("software", UNSET)
        software: PartnerSoftwareCapabilities | Unset
        if isinstance(_software, Unset):
            software = UNSET
        else:
            software = PartnerSoftwareCapabilities.from_dict(_software)

        _hardware = d.pop("hardware", UNSET)
        hardware: PartnerHardwareCapabilities | Unset
        if isinstance(_hardware, Unset):
            hardware = UNSET
        else:
            hardware = PartnerHardwareCapabilities.from_dict(_hardware)

        _integration = d.pop("integration", UNSET)
        integration: PartnerIntegrationCapabilities | Unset
        if isinstance(_integration, Unset):
            integration = UNSET
        else:
            integration = PartnerIntegrationCapabilities.from_dict(_integration)

        _payments = d.pop("payments", UNSET)
        payments: PartnerPaymentsCapabilities | Unset
        if isinstance(_payments, Unset):
            payments = UNSET
        else:
            payments = PartnerPaymentsCapabilities.from_dict(_payments)

        _finance_insurance = d.pop("finance_insurance", UNSET)
        finance_insurance: PartnerFinanceCapabilities | Unset
        if isinstance(_finance_insurance, Unset):
            finance_insurance = UNSET
        else:
            finance_insurance = PartnerFinanceCapabilities.from_dict(_finance_insurance)

        _logistics_technology = d.pop("logistics_technology", UNSET)
        logistics_technology: PartnerLogisticsCapabilities | Unset
        if isinstance(_logistics_technology, Unset):
            logistics_technology = UNSET
        else:
            logistics_technology = PartnerLogisticsCapabilities.from_dict(
                _logistics_technology
            )

        _channel = d.pop("channel", UNSET)
        channel: PartnerChannelCapabilities | Unset
        if isinstance(_channel, Unset):
            channel = UNSET
        else:
            channel = PartnerChannelCapabilities.from_dict(_channel)

        partner_capabilities_by_track = cls(
            software=software,
            hardware=hardware,
            integration=integration,
            payments=payments,
            finance_insurance=finance_insurance,
            logistics_technology=logistics_technology,
            channel=channel,
        )

        return partner_capabilities_by_track
