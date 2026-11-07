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

from ..models.entitlements_plan import EntitlementsPlan, check_entitlements_plan
from ..models.entitlements_state import EntitlementsState, check_entitlements_state
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.billing_exemption import BillingExemption
    from ..models.entitlements_allowances import EntitlementsAllowances
    from ..models.entitlements_areas_item import EntitlementsAreasItem
    from ..models.entitlements_capabilities_item import EntitlementsCapabilitiesItem
    from ..models.entitlements_products import EntitlementsProducts


T = TypeVar("T", bound="Entitlements")


@_attrs_define
class Entitlements:
    """What the organisation's contract entitles it to: its plan and account state, the capabilities (products) it holds,
    the API scopes those unlock, every workspace area with whether it is unlocked and what unlocks it, and its
    allowances. A credential's effective scopes are its key's scopes intersected with these (header Tubebe-Effective-
    Scopes).

    """

    object_: Literal["entitlements"]
    plan: EntitlementsPlan
    """ growth, enterprise and regulated_government are priced for the Mid launch (DS-306) and not sold at Entry
    (DS-118). """
    state: EntitlementsState
    """ Governed account states. pending (DS-317): a prepaid-credits contract made from a quote before its first
    verified top-up; only billing (the top-up) and reads of own data until the top-up makes it active, and nothing
    is rated. restricted: no new commitments or bookings, running operations continue. suspended and terminated:
    reads and export of own data only, plus issuing a recall (POST /recalls, a safety action); a suspended (not
    terminated) account also finishes the deliveries already on the road when the suspension took effect (POST
    /deliveries, POST /files, POST /shipments/{shipment_id}/tracking-events for those shipments only). """
    capabilities: list[EntitlementsCapabilitiesItem]
    scopes: list[str]
    """ The API scopes the capabilities entitle. A key may hold fewer. """
    areas: list[EntitlementsAreasItem]
    """ Every workspace area, in display order; locked areas say what unlocks them. """
    allowances: EntitlementsAllowances
    """ Whole-number allowances by key (for example custom_fields_per_object). An absent key is unlimited. """
    products: EntitlementsProducts
    """ Every product, true when at least one of its capabilities is held. """
    contract_id: str | Unset = UNSET
    """ Absent for a sandbox organisation without a contract (treated as a developer). """
    term_start: datetime.date | Unset = UNSET
    term_end: datetime.date | Unset = UNSET
    order_form: str | Unset = UNSET
    """ Reference of the signed order form. """
    version: int | Unset = UNSET
    billing_exemption: BillingExemption | Unset = UNSET
    """ Present when the organisation is billing-exempt now: its usage is measured and reconciled like everyone's,
    but never billed (usage records inside the exemption carry billing_exempt). Set and lifted only by Tubebe, as an
    owner decision, audited; an organisation cannot change it. Absent when the organisation is billed normally. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        plan: str = self.plan

        state: str = self.state

        capabilities = []
        for capabilities_item_data in self.capabilities:
            capabilities_item = capabilities_item_data.to_dict()
            capabilities.append(capabilities_item)

        scopes = self.scopes

        areas = []
        for areas_item_data in self.areas:
            areas_item = areas_item_data.to_dict()
            areas.append(areas_item)

        allowances = self.allowances.to_dict()

        products = self.products.to_dict()

        contract_id = self.contract_id

        term_start: str | Unset = UNSET
        if not isinstance(self.term_start, Unset):
            term_start = self.term_start.isoformat()

        term_end: str | Unset = UNSET
        if not isinstance(self.term_end, Unset):
            term_end = self.term_end.isoformat()

        order_form = self.order_form

        version = self.version

        billing_exemption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_exemption, Unset):
            billing_exemption = self.billing_exemption.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "plan": plan,
                "state": state,
                "capabilities": capabilities,
                "scopes": scopes,
                "areas": areas,
                "allowances": allowances,
                "products": products,
            }
        )
        if contract_id is not UNSET:
            field_dict["contract_id"] = contract_id
        if term_start is not UNSET:
            field_dict["term_start"] = term_start
        if term_end is not UNSET:
            field_dict["term_end"] = term_end
        if order_form is not UNSET:
            field_dict["order_form"] = order_form
        if version is not UNSET:
            field_dict["version"] = version
        if billing_exemption is not UNSET:
            field_dict["billing_exemption"] = billing_exemption

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.billing_exemption import BillingExemption
        from ..models.entitlements_allowances import (
            EntitlementsAllowances,
        )
        from ..models.entitlements_areas_item import (
            EntitlementsAreasItem,
        )
        from ..models.entitlements_capabilities_item import (
            EntitlementsCapabilitiesItem,
        )
        from ..models.entitlements_products import EntitlementsProducts

        d = dict(src_dict)
        object_ = cast(Literal["entitlements"], d.pop("object"))
        if object_ != "entitlements":
            raise ValueError(f"object must match const 'entitlements', got '{object_}'")

        plan = check_entitlements_plan(d.pop("plan"))

        state = check_entitlements_state(d.pop("state"))

        capabilities = []
        _capabilities = d.pop("capabilities")
        for capabilities_item_data in _capabilities:
            capabilities_item = EntitlementsCapabilitiesItem.from_dict(
                capabilities_item_data
            )

            capabilities.append(capabilities_item)

        scopes = cast(list[str], d.pop("scopes"))

        areas = []
        _areas = d.pop("areas")
        for areas_item_data in _areas:
            areas_item = EntitlementsAreasItem.from_dict(areas_item_data)

            areas.append(areas_item)

        allowances = EntitlementsAllowances.from_dict(d.pop("allowances"))

        products = EntitlementsProducts.from_dict(d.pop("products"))

        contract_id = d.pop("contract_id", UNSET)

        _term_start = d.pop("term_start", UNSET)
        term_start: datetime.date | Unset
        if isinstance(_term_start, Unset):
            term_start = UNSET
        else:
            term_start = datetime.date.fromisoformat(_term_start)

        _term_end = d.pop("term_end", UNSET)
        term_end: datetime.date | Unset
        if isinstance(_term_end, Unset):
            term_end = UNSET
        else:
            term_end = datetime.date.fromisoformat(_term_end)

        order_form = d.pop("order_form", UNSET)

        version = d.pop("version", UNSET)

        _billing_exemption = d.pop("billing_exemption", UNSET)
        billing_exemption: BillingExemption | Unset
        if isinstance(_billing_exemption, Unset):
            billing_exemption = UNSET
        else:
            billing_exemption = BillingExemption.from_dict(_billing_exemption)

        entitlements = cls(
            object_=object_,
            plan=plan,
            state=state,
            capabilities=capabilities,
            scopes=scopes,
            areas=areas,
            allowances=allowances,
            products=products,
            contract_id=contract_id,
            term_start=term_start,
            term_end=term_end,
            order_form=order_form,
            version=version,
            billing_exemption=billing_exemption,
        )

        entitlements.additional_properties = d
        return entitlements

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
