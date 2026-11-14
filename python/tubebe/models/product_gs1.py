# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.product_gs1_status import ProductGS1Status, check_product_gs1_status
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProductGS1")


@_attrs_define
class ProductGS1:
    """The GTIN's GS1 status for the product's organisation (read-only; absent without a GTIN). verified: the GTIN is
    under a GS1 company prefix that Tubebe checked against the GS1 member organisation's evidence (GS1 Kenya's
    membership certificate or licence letter) for this organisation. outside_verified_prefix: the organisation has
    verified prefixes but this GTIN is under none of them (a typing error, or another company's GTIN). unverified:
    nothing verified yet; the GTIN is self-declared and only its check digit is proven. A GTIN-8 is never verified
    here (GS1-8 prefixes are licensed per item). To have a prefix verified, send the certificate to
    support@tubebe.africa.

    """

    status: ProductGS1Status
    company_prefix: str | Unset = UNSET
    """ The verified GS1 company prefix the GTIN is under (verified only). """
    verified_at: datetime.datetime | Unset = UNSET
    """ When Tubebe verified that prefix (verified only). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        company_prefix = self.company_prefix

        verified_at: str | Unset = UNSET
        if not isinstance(self.verified_at, Unset):
            verified_at = self.verified_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if company_prefix is not UNSET:
            field_dict["company_prefix"] = company_prefix
        if verified_at is not UNSET:
            field_dict["verified_at"] = verified_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        status = check_product_gs1_status(d.pop("status"))

        company_prefix = d.pop("company_prefix", UNSET)

        _verified_at = d.pop("verified_at", UNSET)
        verified_at: datetime.datetime | Unset
        if isinstance(_verified_at, Unset):
            verified_at = UNSET
        else:
            verified_at = datetime.datetime.fromisoformat(_verified_at)

        product_gs1 = cls(
            status=status,
            company_prefix=company_prefix,
            verified_at=verified_at,
        )

        product_gs1.additional_properties = d
        return product_gs1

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
