# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.payment_destination_version_risk_tier_type_1 import (
    PaymentDestinationVersionRiskTierType1,
    check_payment_destination_version_risk_tier_type_1,
)
from ..models.payment_destination_version_risk_tier_type_2_type_1 import (
    PaymentDestinationVersionRiskTierType2Type1,
    check_payment_destination_version_risk_tier_type_2_type_1,
)
from ..models.payment_destination_version_risk_tier_type_3_type_1 import (
    PaymentDestinationVersionRiskTierType3Type1,
    check_payment_destination_version_risk_tier_type_3_type_1,
)
from ..models.payment_destination_version_verification_method_type_1 import (
    PaymentDestinationVersionVerificationMethodType1,
    check_payment_destination_version_verification_method_type_1,
)
from ..models.payment_destination_version_verification_method_type_2_type_1 import (
    PaymentDestinationVersionVerificationMethodType2Type1,
    check_payment_destination_version_verification_method_type_2_type_1,
)
from ..models.payment_destination_version_verification_method_type_3_type_1 import (
    PaymentDestinationVersionVerificationMethodType3Type1,
    check_payment_destination_version_verification_method_type_3_type_1,
)
from ..models.payment_destination_version_verification_status import (
    PaymentDestinationVersionVerificationStatus,
    check_payment_destination_version_verification_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.destination_identifiers import DestinationIdentifiers


T = TypeVar("T", bound="PaymentDestinationVersion")


@_attrs_define
class PaymentDestinationVersion:
    """One immutable version of a destination. It receives payments or payouts only once verified (ownership evidence
    checked and decided by two Tubebe operators), confirmed out of band through a contact on file before the request,
    and past its cooling-off (ADR-RAIL-07).

    """

    version: int
    identifiers: DestinationIdentifiers
    """ Per scheme: mpesa_paybill business_short_code (and optionally account_reference); mpesa_till till_number;
    bank_account bank_code and account_number; mpesa_phone mpesa_phone. Nothing else. """
    display_name: str
    verification_status: PaymentDestinationVersionVerificationStatus
    created_at: datetime.datetime
    registered_name: None | str | Unset = UNSET
    """ Name on the Paybill, Till or bank account, as verified. """
    verification_method: (
        None
        | PaymentDestinationVersionVerificationMethodType1
        | PaymentDestinationVersionVerificationMethodType2Type1
        | PaymentDestinationVersionVerificationMethodType3Type1
        | Unset
    ) = UNSET
    ownership_evidence_file_ids: list[str] | Unset = UNSET
    out_of_band_confirmed_at: datetime.datetime | None | Unset = UNSET
    risk_tier: (
        None
        | PaymentDestinationVersionRiskTierType1
        | PaymentDestinationVersionRiskTierType2Type1
        | PaymentDestinationVersionRiskTierType3Type1
        | Unset
    ) = UNSET
    """ Sets the cooling-off (ADR-RAIL-07). """
    payouts_allowed_from: datetime.datetime | None | Unset = UNSET
    """ End of the cooling-off. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        identifiers = self.identifiers.to_dict()

        display_name = self.display_name

        verification_status: str = self.verification_status

        created_at = self.created_at.isoformat()

        registered_name: None | str | Unset
        if isinstance(self.registered_name, Unset):
            registered_name = UNSET
        else:
            registered_name = self.registered_name

        verification_method: None | str | Unset
        if isinstance(self.verification_method, Unset):
            verification_method = UNSET
        elif (
            isinstance(self.verification_method, str)
            or isinstance(self.verification_method, str)
            or isinstance(self.verification_method, str)
        ):
            verification_method = self.verification_method
        else:
            verification_method = self.verification_method

        ownership_evidence_file_ids: list[str] | Unset = UNSET
        if not isinstance(self.ownership_evidence_file_ids, Unset):
            ownership_evidence_file_ids = self.ownership_evidence_file_ids

        out_of_band_confirmed_at: None | str | Unset
        if isinstance(self.out_of_band_confirmed_at, Unset):
            out_of_band_confirmed_at = UNSET
        elif isinstance(self.out_of_band_confirmed_at, datetime.datetime):
            out_of_band_confirmed_at = self.out_of_band_confirmed_at.isoformat()
        else:
            out_of_band_confirmed_at = self.out_of_band_confirmed_at

        risk_tier: None | str | Unset
        if isinstance(self.risk_tier, Unset):
            risk_tier = UNSET
        elif (
            isinstance(self.risk_tier, str)
            or isinstance(self.risk_tier, str)
            or isinstance(self.risk_tier, str)
        ):
            risk_tier = self.risk_tier
        else:
            risk_tier = self.risk_tier

        payouts_allowed_from: None | str | Unset
        if isinstance(self.payouts_allowed_from, Unset):
            payouts_allowed_from = UNSET
        elif isinstance(self.payouts_allowed_from, datetime.datetime):
            payouts_allowed_from = self.payouts_allowed_from.isoformat()
        else:
            payouts_allowed_from = self.payouts_allowed_from

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "identifiers": identifiers,
                "display_name": display_name,
                "verification_status": verification_status,
                "created_at": created_at,
            }
        )
        if registered_name is not UNSET:
            field_dict["registered_name"] = registered_name
        if verification_method is not UNSET:
            field_dict["verification_method"] = verification_method
        if ownership_evidence_file_ids is not UNSET:
            field_dict["ownership_evidence_file_ids"] = ownership_evidence_file_ids
        if out_of_band_confirmed_at is not UNSET:
            field_dict["out_of_band_confirmed_at"] = out_of_band_confirmed_at
        if risk_tier is not UNSET:
            field_dict["risk_tier"] = risk_tier
        if payouts_allowed_from is not UNSET:
            field_dict["payouts_allowed_from"] = payouts_allowed_from

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.destination_identifiers import (
            DestinationIdentifiers,
        )

        d = dict(src_dict)
        version = d.pop("version")

        identifiers = DestinationIdentifiers.from_dict(d.pop("identifiers"))

        display_name = d.pop("display_name")

        verification_status = check_payment_destination_version_verification_status(
            d.pop("verification_status")
        )

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_registered_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        registered_name = _parse_registered_name(d.pop("registered_name", UNSET))

        def _parse_verification_method(
            data: object,
        ) -> (
            None
            | PaymentDestinationVersionVerificationMethodType1
            | PaymentDestinationVersionVerificationMethodType2Type1
            | PaymentDestinationVersionVerificationMethodType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verification_method_type_1 = (
                    check_payment_destination_version_verification_method_type_1(data)
                )

                return verification_method_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verification_method_type_2_type_1 = (
                    check_payment_destination_version_verification_method_type_2_type_1(
                        data
                    )
                )

                return verification_method_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verification_method_type_3_type_1 = (
                    check_payment_destination_version_verification_method_type_3_type_1(
                        data
                    )
                )

                return verification_method_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PaymentDestinationVersionVerificationMethodType1
                | PaymentDestinationVersionVerificationMethodType2Type1
                | PaymentDestinationVersionVerificationMethodType3Type1
                | Unset,
                data,
            )

        verification_method = _parse_verification_method(
            d.pop("verification_method", UNSET)
        )

        ownership_evidence_file_ids = cast(
            list[str], d.pop("ownership_evidence_file_ids", UNSET)
        )

        def _parse_out_of_band_confirmed_at(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                out_of_band_confirmed_at_type_0 = datetime.datetime.fromisoformat(data)

                return out_of_band_confirmed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        out_of_band_confirmed_at = _parse_out_of_band_confirmed_at(
            d.pop("out_of_band_confirmed_at", UNSET)
        )

        def _parse_risk_tier(
            data: object,
        ) -> (
            None
            | PaymentDestinationVersionRiskTierType1
            | PaymentDestinationVersionRiskTierType2Type1
            | PaymentDestinationVersionRiskTierType3Type1
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                risk_tier_type_1 = check_payment_destination_version_risk_tier_type_1(
                    data
                )

                return risk_tier_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                risk_tier_type_2_type_1 = (
                    check_payment_destination_version_risk_tier_type_2_type_1(data)
                )

                return risk_tier_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                risk_tier_type_3_type_1 = (
                    check_payment_destination_version_risk_tier_type_3_type_1(data)
                )

                return risk_tier_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | PaymentDestinationVersionRiskTierType1
                | PaymentDestinationVersionRiskTierType2Type1
                | PaymentDestinationVersionRiskTierType3Type1
                | Unset,
                data,
            )

        risk_tier = _parse_risk_tier(d.pop("risk_tier", UNSET))

        def _parse_payouts_allowed_from(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payouts_allowed_from_type_0 = datetime.datetime.fromisoformat(data)

                return payouts_allowed_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        payouts_allowed_from = _parse_payouts_allowed_from(
            d.pop("payouts_allowed_from", UNSET)
        )

        payment_destination_version = cls(
            version=version,
            identifiers=identifiers,
            display_name=display_name,
            verification_status=verification_status,
            created_at=created_at,
            registered_name=registered_name,
            verification_method=verification_method,
            ownership_evidence_file_ids=ownership_evidence_file_ids,
            out_of_band_confirmed_at=out_of_band_confirmed_at,
            risk_tier=risk_tier,
            payouts_allowed_from=payouts_allowed_from,
        )

        payment_destination_version.additional_properties = d
        return payment_destination_version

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
