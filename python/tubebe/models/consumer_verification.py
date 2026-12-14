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

from ..models.consumer_verification_secure_code_type_1 import (
    ConsumerVerificationSecureCodeType1,
    check_consumer_verification_secure_code_type_1,
)
from ..models.consumer_verification_secure_code_type_2_type_1 import (
    ConsumerVerificationSecureCodeType2Type1,
    check_consumer_verification_secure_code_type_2_type_1,
)
from ..models.consumer_verification_secure_code_type_3_type_1 import (
    ConsumerVerificationSecureCodeType3Type1,
    check_consumer_verification_secure_code_type_3_type_1,
)
from ..models.consumer_verification_status import (
    ConsumerVerificationStatus,
    check_consumer_verification_status,
)
from ..models.consumer_verification_verdict import (
    ConsumerVerificationVerdict,
    check_consumer_verification_verdict,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.consumer_verification_checks_item import (
        ConsumerVerificationChecksItem,
    )
    from ..models.consumer_verification_recall_type_0 import (
        ConsumerVerificationRecallType0,
    )


T = TypeVar("T", bound="ConsumerVerification")


@_attrs_define
class ConsumerVerification:
    object_: Literal["consumer_verification"]
    verdict: ConsumerVerificationVerdict
    """ The trust engine's verdict, the same rules as an organisation's verification (0372). unknown: no check ran
    (a code not issued through Tubebe, or a brand that has not switched consumer checks on). Never says genuine. """
    reasons: list[str]
    """ The engine's stable reason codes; the first decided (for example expired, already_dispensed,
    checked_from_several_places). """
    checks: list[ConsumerVerificationChecksItem]
    """ What was checked: identity, commissioning, state, batch_expiry, scan_history and physical_binding, each
    pass, fail or not_checked. physical_binding (the pack itself) is never checked at the Basic tier. """
    status: ConsumerVerificationStatus
    gtin: str
    previous_checks: int
    repeat_warning: bool
    message: str
    """ Plain-language answer for the consumer (never says genuine). On POST /public/verifications, in Kiswahili
    when Accept-Language asks for sw (Content-Language says which), else English. """
    checked_at: datetime.datetime
    policy_version: str
    """ The trust rule set that produced the verdict. """
    secure_code_available: bool
    """ The pack carries a hidden code and none was presented, or the one presented did not match: the page offers
    to check it. False when the brand does not use hidden codes. """
    secure_code: (
        ConsumerVerificationSecureCodeType1
        | ConsumerVerificationSecureCodeType2Type1
        | ConsumerVerificationSecureCodeType3Type1
        | None
    )
    """ What the hidden code showed, when one was presented (null otherwise). first: issued for this pack and not
    used before, now recorded as used. used_by_you: this device revealed it earlier. used_at_dispensing: the
    pharmacy revealed it when it dispensed the pack. already_used: revealed earlier by someone else (suspicious).
    mismatch: wrong code (suspicious). locked: too many wrong codes. none: the pack has no hidden code. Never says
    genuine. """
    secure_code_first_used_on: datetime.date | None
    """ The date (EAT) of the first reveal, on used_by_you, used_at_dispensing and already_used; null otherwise. """
    brand: None | str | Unset = UNSET
    """ The brand's public (trading) name. """
    product: None | str | Unset = UNSET
    batch: None | str | Unset = UNSET
    expiry: None | str | Unset = UNSET
    dispensed_on: datetime.date | None | Unset = UNSET
    """ The day a pharmacy dispensed the pack (Nairobi date). Set only when status is dispensed. """
    dispensed_town: None | str | Unset = UNSET
    """ The town (city, else county) of the outlet that dispensed it; never a street or premises. """
    dispensed_by: None | str | Unset = UNSET
    """ The outlet's trading name, only when it chose to be named. """
    recall: ConsumerVerificationRecallType0 | None | Unset = UNSET
    first_checked_at: datetime.datetime | None | Unset = UNSET
    report_token: str | Unset = UNSET
    """ Present only on a suspicious, invalid or do_not_use answer of a brand that accepts consumer reports (sandbox
    only for now): lets the consumer report the product to the brand within 24 hours. Opaque; pass it back
    unchanged. """
    report_token_withheld: bool | Unset = UNSET
    """ True in place of report_token on a replayed answer: the token is shown once. """
    reveal_receipt: str | Unset = UNSET
    """ Only on a first reveal: keep it on this device and send it with later checks of the same code. Opaque. """
    reveal_receipt_withheld: bool | Unset = UNSET
    """ True in place of reveal_receipt on a replayed answer: the receipt is shown once. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.consumer_verification_recall_type_0 import (
            ConsumerVerificationRecallType0,
        )

        object_ = self.object_

        verdict: str = self.verdict

        reasons = self.reasons

        checks = []
        for checks_item_data in self.checks:
            checks_item = checks_item_data.to_dict()
            checks.append(checks_item)

        status: str = self.status

        gtin = self.gtin

        previous_checks = self.previous_checks

        repeat_warning = self.repeat_warning

        message = self.message

        checked_at = self.checked_at.isoformat()

        policy_version = self.policy_version

        secure_code_available = self.secure_code_available

        secure_code: None | str
        if (
            isinstance(self.secure_code, str)
            or isinstance(self.secure_code, str)
            or isinstance(self.secure_code, str)
        ):
            secure_code = self.secure_code
        else:
            secure_code = self.secure_code

        secure_code_first_used_on: None | str
        if isinstance(self.secure_code_first_used_on, datetime.date):
            secure_code_first_used_on = self.secure_code_first_used_on.isoformat()
        else:
            secure_code_first_used_on = self.secure_code_first_used_on

        brand: None | str | Unset
        if isinstance(self.brand, Unset):
            brand = UNSET
        else:
            brand = self.brand

        product: None | str | Unset
        if isinstance(self.product, Unset):
            product = UNSET
        else:
            product = self.product

        batch: None | str | Unset
        if isinstance(self.batch, Unset):
            batch = UNSET
        else:
            batch = self.batch

        expiry: None | str | Unset
        if isinstance(self.expiry, Unset):
            expiry = UNSET
        else:
            expiry = self.expiry

        dispensed_on: None | str | Unset
        if isinstance(self.dispensed_on, Unset):
            dispensed_on = UNSET
        elif isinstance(self.dispensed_on, datetime.date):
            dispensed_on = self.dispensed_on.isoformat()
        else:
            dispensed_on = self.dispensed_on

        dispensed_town: None | str | Unset
        if isinstance(self.dispensed_town, Unset):
            dispensed_town = UNSET
        else:
            dispensed_town = self.dispensed_town

        dispensed_by: None | str | Unset
        if isinstance(self.dispensed_by, Unset):
            dispensed_by = UNSET
        else:
            dispensed_by = self.dispensed_by

        recall: dict[str, Any] | None | Unset
        if isinstance(self.recall, Unset):
            recall = UNSET
        elif isinstance(self.recall, ConsumerVerificationRecallType0):
            recall = self.recall.to_dict()
        else:
            recall = self.recall

        first_checked_at: None | str | Unset
        if isinstance(self.first_checked_at, Unset):
            first_checked_at = UNSET
        elif isinstance(self.first_checked_at, datetime.datetime):
            first_checked_at = self.first_checked_at.isoformat()
        else:
            first_checked_at = self.first_checked_at

        report_token = self.report_token

        report_token_withheld = self.report_token_withheld

        reveal_receipt = self.reveal_receipt

        reveal_receipt_withheld = self.reveal_receipt_withheld

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "verdict": verdict,
                "reasons": reasons,
                "checks": checks,
                "status": status,
                "gtin": gtin,
                "previous_checks": previous_checks,
                "repeat_warning": repeat_warning,
                "message": message,
                "checked_at": checked_at,
                "policy_version": policy_version,
                "secure_code_available": secure_code_available,
                "secure_code": secure_code,
                "secure_code_first_used_on": secure_code_first_used_on,
            }
        )
        if brand is not UNSET:
            field_dict["brand"] = brand
        if product is not UNSET:
            field_dict["product"] = product
        if batch is not UNSET:
            field_dict["batch"] = batch
        if expiry is not UNSET:
            field_dict["expiry"] = expiry
        if dispensed_on is not UNSET:
            field_dict["dispensed_on"] = dispensed_on
        if dispensed_town is not UNSET:
            field_dict["dispensed_town"] = dispensed_town
        if dispensed_by is not UNSET:
            field_dict["dispensed_by"] = dispensed_by
        if recall is not UNSET:
            field_dict["recall"] = recall
        if first_checked_at is not UNSET:
            field_dict["first_checked_at"] = first_checked_at
        if report_token is not UNSET:
            field_dict["report_token"] = report_token
        if report_token_withheld is not UNSET:
            field_dict["report_token_withheld"] = report_token_withheld
        if reveal_receipt is not UNSET:
            field_dict["reveal_receipt"] = reveal_receipt
        if reveal_receipt_withheld is not UNSET:
            field_dict["reveal_receipt_withheld"] = reveal_receipt_withheld

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.consumer_verification_checks_item import (
            ConsumerVerificationChecksItem,
        )
        from ..models.consumer_verification_recall_type_0 import (
            ConsumerVerificationRecallType0,
        )

        d = dict(src_dict)
        object_ = cast(Literal["consumer_verification"], d.pop("object"))
        if object_ != "consumer_verification":
            raise ValueError(
                f"object must match const 'consumer_verification', got '{object_}'"
            )

        verdict = check_consumer_verification_verdict(d.pop("verdict"))

        reasons = cast(list[str], d.pop("reasons"))

        checks = []
        _checks = d.pop("checks")
        for checks_item_data in _checks:
            checks_item = ConsumerVerificationChecksItem.from_dict(checks_item_data)

            checks.append(checks_item)

        status = check_consumer_verification_status(d.pop("status"))

        gtin = d.pop("gtin")

        previous_checks = d.pop("previous_checks")

        repeat_warning = d.pop("repeat_warning")

        message = d.pop("message")

        checked_at = datetime.datetime.fromisoformat(d.pop("checked_at"))

        policy_version = d.pop("policy_version")

        secure_code_available = d.pop("secure_code_available")

        def _parse_secure_code(
            data: object,
        ) -> (
            ConsumerVerificationSecureCodeType1
            | ConsumerVerificationSecureCodeType2Type1
            | ConsumerVerificationSecureCodeType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                secure_code_type_1 = check_consumer_verification_secure_code_type_1(
                    data
                )

                return secure_code_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                secure_code_type_2_type_1 = (
                    check_consumer_verification_secure_code_type_2_type_1(data)
                )

                return secure_code_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                secure_code_type_3_type_1 = (
                    check_consumer_verification_secure_code_type_3_type_1(data)
                )

                return secure_code_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ConsumerVerificationSecureCodeType1
                | ConsumerVerificationSecureCodeType2Type1
                | ConsumerVerificationSecureCodeType3Type1
                | None,
                data,
            )

        secure_code = _parse_secure_code(d.pop("secure_code"))

        def _parse_secure_code_first_used_on(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                secure_code_first_used_on_type_0 = datetime.date.fromisoformat(data)

                return secure_code_first_used_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        secure_code_first_used_on = _parse_secure_code_first_used_on(
            d.pop("secure_code_first_used_on")
        )

        def _parse_brand(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brand = _parse_brand(d.pop("brand", UNSET))

        def _parse_product(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product = _parse_product(d.pop("product", UNSET))

        def _parse_batch(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        batch = _parse_batch(d.pop("batch", UNSET))

        def _parse_expiry(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expiry = _parse_expiry(d.pop("expiry", UNSET))

        def _parse_dispensed_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                dispensed_on_type_0 = datetime.date.fromisoformat(data)

                return dispensed_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        dispensed_on = _parse_dispensed_on(d.pop("dispensed_on", UNSET))

        def _parse_dispensed_town(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dispensed_town = _parse_dispensed_town(d.pop("dispensed_town", UNSET))

        def _parse_dispensed_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dispensed_by = _parse_dispensed_by(d.pop("dispensed_by", UNSET))

        def _parse_recall(
            data: object,
        ) -> ConsumerVerificationRecallType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recall_type_0 = ConsumerVerificationRecallType0.from_dict(data)

                return recall_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConsumerVerificationRecallType0 | None | Unset, data)

        recall = _parse_recall(d.pop("recall", UNSET))

        def _parse_first_checked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_checked_at_type_0 = datetime.datetime.fromisoformat(data)

                return first_checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        first_checked_at = _parse_first_checked_at(d.pop("first_checked_at", UNSET))

        report_token = d.pop("report_token", UNSET)

        report_token_withheld = d.pop("report_token_withheld", UNSET)

        reveal_receipt = d.pop("reveal_receipt", UNSET)

        reveal_receipt_withheld = d.pop("reveal_receipt_withheld", UNSET)

        consumer_verification = cls(
            object_=object_,
            verdict=verdict,
            reasons=reasons,
            checks=checks,
            status=status,
            gtin=gtin,
            previous_checks=previous_checks,
            repeat_warning=repeat_warning,
            message=message,
            checked_at=checked_at,
            policy_version=policy_version,
            secure_code_available=secure_code_available,
            secure_code=secure_code,
            secure_code_first_used_on=secure_code_first_used_on,
            brand=brand,
            product=product,
            batch=batch,
            expiry=expiry,
            dispensed_on=dispensed_on,
            dispensed_town=dispensed_town,
            dispensed_by=dispensed_by,
            recall=recall,
            first_checked_at=first_checked_at,
            report_token=report_token,
            report_token_withheld=report_token_withheld,
            reveal_receipt=reveal_receipt,
            reveal_receipt_withheld=reveal_receipt_withheld,
        )

        consumer_verification.additional_properties = d
        return consumer_verification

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
