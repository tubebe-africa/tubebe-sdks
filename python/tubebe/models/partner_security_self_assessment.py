# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.partner_security_self_assessment_support_hours import (
    PartnerSecuritySelfAssessmentSupportHours,
    check_partner_security_self_assessment_support_hours,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PartnerSecuritySelfAssessment")


@_attrs_define
class PartnerSecuritySelfAssessment:
    """Self-declared. Never passwords, production keys or penetration-test reports."""

    security_contact_email: str | Unset = UNSET
    has_security_policy: bool | Unset = UNSET
    data_regions: list[str] | Unset = UNSET
    support_hours: PartnerSecuritySelfAssessmentSupportHours | Unset = UNSET
    has_incident_process: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        security_contact_email = self.security_contact_email

        has_security_policy = self.has_security_policy

        data_regions: list[str] | Unset = UNSET
        if not isinstance(self.data_regions, Unset):
            data_regions = self.data_regions

        support_hours: str | Unset = UNSET
        if not isinstance(self.support_hours, Unset):
            support_hours = self.support_hours

        has_incident_process = self.has_incident_process

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if security_contact_email is not UNSET:
            field_dict["security_contact_email"] = security_contact_email
        if has_security_policy is not UNSET:
            field_dict["has_security_policy"] = has_security_policy
        if data_regions is not UNSET:
            field_dict["data_regions"] = data_regions
        if support_hours is not UNSET:
            field_dict["support_hours"] = support_hours
        if has_incident_process is not UNSET:
            field_dict["has_incident_process"] = has_incident_process

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        security_contact_email = d.pop("security_contact_email", UNSET)

        has_security_policy = d.pop("has_security_policy", UNSET)

        data_regions = cast(list[str], d.pop("data_regions", UNSET))

        _support_hours = d.pop("support_hours", UNSET)
        support_hours: PartnerSecuritySelfAssessmentSupportHours | Unset
        if isinstance(_support_hours, Unset):
            support_hours = UNSET
        else:
            support_hours = check_partner_security_self_assessment_support_hours(
                _support_hours
            )

        has_incident_process = d.pop("has_incident_process", UNSET)

        partner_security_self_assessment = cls(
            security_contact_email=security_contact_email,
            has_security_policy=has_security_policy,
            data_regions=data_regions,
            support_hours=support_hours,
            has_incident_process=has_incident_process,
        )

        return partner_security_self_assessment
