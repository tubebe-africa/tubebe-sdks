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

from ..models.acceptance_evidence import AcceptanceEvidence, check_acceptance_evidence
from ..models.e_invoice_kind import EInvoiceKind, check_e_invoice_kind
from ..models.e_invoice_next_action import (
    EInvoiceNextAction,
    check_e_invoice_next_action,
)
from ..models.e_invoice_state import EInvoiceState, check_e_invoice_state
from ..models.fiscal_route import FiscalRoute, check_fiscal_route
from ..models.integrator_of_record import IntegratorOfRecord, check_integrator_of_record
from ..models.route_mode import RouteMode, check_route_mode

if TYPE_CHECKING:
    from ..models.fiscal_data import FiscalData
    from ..models.fiscal_rejection import FiscalRejection


T = TypeVar("T", bound="EInvoice")


@_attrs_define
class EInvoice:
    id: str
    object_: Literal["e_invoice"]
    invoice_id: str
    """ The canonical invoice or credit note this fiscal document belongs to. """
    kind: EInvoiceKind
    original_e_invoice_id: None | str
    """ Credit notes only: always issued through the same solution as this original. """
    state: EInvoiceState
    """ Fiscal state (G1 advisory D8). Clients must tolerate unknown values. Only `accepted` means validated by KRA.
    `not_submitted`: frozen and checked, waiting for its route (no invoice number yet). `queued`: numbered on its
    solution, waiting to be sent. `submitting`: sent (or being processed by the integrator), no answer yet.
    `unknown`: sent without a definitive answer (for example a timeout): Tubebe reconciles it with evidence before
    anything else and never sends it blind or through another route. `rejected`: KRA's definitive rejection.
    `correction_required`: the rejected invoice was voided; its correction is a new invoice.
     """
    status_label: str
    """ What to show people, for example "Outcome not yet confirmed by KRA". Never "validated" unless state is
    accepted. """
    next_action: EInvoiceNextAction
    """ What the seller can do. Clients must tolerate unknown values. """
    hold_reason: None | str
    """ Seller only: why a not_submitted or queued document waits (a code, for example route_flag_off,
    original_not_accepted). """
    route: FiscalRoute | None
    """ Set when queued; never changes. """
    route_mode: None | RouteMode
    integrator_of_record: IntegratorOfRecord | None
    trade_ids: list[str]
    invoice_sequence: int | None
    """ The invoice number on its solution (OSCU invcNo): set when queued, never reused, never changed. """
    fiscal_data: FiscalData | None
    """ Present only when state is accepted. """
    rejection: FiscalRejection | None
    accepted_at: datetime.datetime | None
    acceptance_evidence: AcceptanceEvidence | None
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.fiscal_data import FiscalData
        from ..models.fiscal_rejection import FiscalRejection

        id = self.id

        object_ = self.object_

        invoice_id = self.invoice_id

        kind: str = self.kind

        original_e_invoice_id: None | str
        original_e_invoice_id = self.original_e_invoice_id

        state: str = self.state

        status_label = self.status_label

        next_action: str = self.next_action

        hold_reason: None | str
        hold_reason = self.hold_reason

        route: None | str
        if isinstance(self.route, str):
            route = self.route
        else:
            route = self.route

        route_mode: None | str
        if isinstance(self.route_mode, str):
            route_mode = self.route_mode
        else:
            route_mode = self.route_mode

        integrator_of_record: None | str
        if isinstance(self.integrator_of_record, str):
            integrator_of_record = self.integrator_of_record
        else:
            integrator_of_record = self.integrator_of_record

        trade_ids = self.trade_ids

        invoice_sequence: int | None
        invoice_sequence = self.invoice_sequence

        fiscal_data: dict[str, Any] | None
        if isinstance(self.fiscal_data, FiscalData):
            fiscal_data = self.fiscal_data.to_dict()
        else:
            fiscal_data = self.fiscal_data

        rejection: dict[str, Any] | None
        if isinstance(self.rejection, FiscalRejection):
            rejection = self.rejection.to_dict()
        else:
            rejection = self.rejection

        accepted_at: None | str
        if isinstance(self.accepted_at, datetime.datetime):
            accepted_at = self.accepted_at.isoformat()
        else:
            accepted_at = self.accepted_at

        acceptance_evidence: None | str
        if isinstance(self.acceptance_evidence, str):
            acceptance_evidence = self.acceptance_evidence
        else:
            acceptance_evidence = self.acceptance_evidence

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "invoice_id": invoice_id,
                "kind": kind,
                "original_e_invoice_id": original_e_invoice_id,
                "state": state,
                "status_label": status_label,
                "next_action": next_action,
                "hold_reason": hold_reason,
                "route": route,
                "route_mode": route_mode,
                "integrator_of_record": integrator_of_record,
                "trade_ids": trade_ids,
                "invoice_sequence": invoice_sequence,
                "fiscal_data": fiscal_data,
                "rejection": rejection,
                "accepted_at": accepted_at,
                "acceptance_evidence": acceptance_evidence,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.fiscal_data import FiscalData
        from ..models.fiscal_rejection import FiscalRejection

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["e_invoice"], d.pop("object"))
        if object_ != "e_invoice":
            raise ValueError(f"object must match const 'e_invoice', got '{object_}'")

        invoice_id = d.pop("invoice_id")

        kind = check_e_invoice_kind(d.pop("kind"))

        def _parse_original_e_invoice_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        original_e_invoice_id = _parse_original_e_invoice_id(
            d.pop("original_e_invoice_id")
        )

        state = check_e_invoice_state(d.pop("state"))

        status_label = d.pop("status_label")

        next_action = check_e_invoice_next_action(d.pop("next_action"))

        def _parse_hold_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        hold_reason = _parse_hold_reason(d.pop("hold_reason"))

        def _parse_route(data: object) -> FiscalRoute | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_type_0 = check_fiscal_route(data)

                return route_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FiscalRoute | None, data)

        route = _parse_route(d.pop("route"))

        def _parse_route_mode(data: object) -> None | RouteMode:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_mode_type_0 = check_route_mode(data)

                return route_mode_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RouteMode, data)

        route_mode = _parse_route_mode(d.pop("route_mode"))

        def _parse_integrator_of_record(data: object) -> IntegratorOfRecord | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                integrator_of_record_type_0 = check_integrator_of_record(data)

                return integrator_of_record_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IntegratorOfRecord | None, data)

        integrator_of_record = _parse_integrator_of_record(
            d.pop("integrator_of_record")
        )

        trade_ids = cast(list[str], d.pop("trade_ids"))

        def _parse_invoice_sequence(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        invoice_sequence = _parse_invoice_sequence(d.pop("invoice_sequence"))

        def _parse_fiscal_data(data: object) -> FiscalData | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fiscal_data_type_0 = FiscalData.from_dict(data)

                return fiscal_data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FiscalData | None, data)

        fiscal_data = _parse_fiscal_data(d.pop("fiscal_data"))

        def _parse_rejection(data: object) -> FiscalRejection | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rejection_type_0 = FiscalRejection.from_dict(data)

                return rejection_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FiscalRejection | None, data)

        rejection = _parse_rejection(d.pop("rejection"))

        def _parse_accepted_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_at_type_0 = datetime.datetime.fromisoformat(data)

                return accepted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        accepted_at = _parse_accepted_at(d.pop("accepted_at"))

        def _parse_acceptance_evidence(data: object) -> AcceptanceEvidence | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                acceptance_evidence_type_0 = check_acceptance_evidence(data)

                return acceptance_evidence_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AcceptanceEvidence | None, data)

        acceptance_evidence = _parse_acceptance_evidence(d.pop("acceptance_evidence"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        e_invoice = cls(
            id=id,
            object_=object_,
            invoice_id=invoice_id,
            kind=kind,
            original_e_invoice_id=original_e_invoice_id,
            state=state,
            status_label=status_label,
            next_action=next_action,
            hold_reason=hold_reason,
            route=route,
            route_mode=route_mode,
            integrator_of_record=integrator_of_record,
            trade_ids=trade_ids,
            invoice_sequence=invoice_sequence,
            fiscal_data=fiscal_data,
            rejection=rejection,
            accepted_at=accepted_at,
            acceptance_evidence=acceptance_evidence,
            created_at=created_at,
            updated_at=updated_at,
        )

        e_invoice.additional_properties = d
        return e_invoice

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
