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

from ..models.connection_last_sync_status_type_1 import (
    ConnectionLastSyncStatusType1,
    check_connection_last_sync_status_type_1,
)
from ..models.connection_last_sync_status_type_2_type_1 import (
    ConnectionLastSyncStatusType2Type1,
    check_connection_last_sync_status_type_2_type_1,
)
from ..models.connection_last_sync_status_type_3_type_1 import (
    ConnectionLastSyncStatusType3Type1,
    check_connection_last_sync_status_type_3_type_1,
)
from ..models.connection_status import ConnectionStatus, check_connection_status
from ..models.connection_system_type import (
    ConnectionSystemType,
    check_connection_system_type,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.connection_certificate import ConnectionCertificate
    from ..models.connection_idle_pause import ConnectionIdlePause
    from ..models.connection_probation_limit import ConnectionProbationLimit
    from ..models.connector_deprecation import ConnectorDeprecation
    from ..models.credential_ref import CredentialRef


T = TypeVar("T", bound="Connection")


@_attrs_define
class Connection:
    """One external system your organisation connected to Tubebe: an ERP, WMS, POS, e-commerce store or carrier TMS. Its ID
    (`con_…`) is what every later write names in the `Tubebe-Connection` header (origin), and what every integration
    exception names. A connection holds no credential of the external system. Payment, banking, wallet and lending
    systems are not connections (API exposure policy, layer 1). Disabling is final; a disabled connection is kept, with
    its exceptions and the origin of what it created.

    """

    id: str
    object_: Literal["connection"]
    system_type: ConnectionSystemType
    """ erp (orders, invoices, products), wms (stock of a warehouse), pos (sales at an outlet), ecommerce (an online
    store), tms (a carrier's transport system), other (another trade system). Never a payment, banking, wallet or
    lending system. """
    vendor: str
    """ The product, for example Odoo, SAP Business One, Sage 200 Evolution or Shopify. """
    display_name: str
    """ Your name for it, unique among your connections that are not disabled. """
    status: ConnectionStatus
    """ active: writes may name it. paused: kept, and writes may still name it (pause your sync). disabled: final;
    writes and exceptions may no longer name it. """
    last_sync_at: datetime.datetime | None
    """ When the connector last reported a sync (PATCH); null until it does. """
    last_sync_status: (
        ConnectionLastSyncStatusType1
        | ConnectionLastSyncStatusType2Type1
        | ConnectionLastSyncStatusType3Type1
        | None
    )
    """ How that sync ended, as the connector reported it. """
    credential_ref: CredentialRef | None
    """ Where the connector keeps the external system's credential, or null. Never the credential itself. """
    created_at: datetime.datetime
    updated_at: datetime.datetime
    disabled_reason: str | Unset = UNSET
    """ Why it was disabled. Present once disabled. """
    disabled_at: datetime.datetime | Unset = UNSET
    """ Present once disabled. """
    partner_listing_id: None | str | Unset = UNSET
    """ The certified partner app's listing (`lst_…`) this connection came from, or null. Linking records which
    partner app you connected; it grants the partner no access to the connection or to anything of yours. """
    certificate: ConnectionCertificate | Unset = UNSET
    """ The certificate of the partner listing a connection names (`partner_listing_id`), as anyone can check it on
    the developer portal: read live on every request (a suspension or revocation shows on the next read), never
    cached. Only the public certificate record's fields, never review notes, evidence or anything else of the
    partner's. Present only while `certificate_verification_enabled` is on for your organisation and the connection
    names a listing; absent otherwise. The current certificate is the one in force (certified or suspended), else
    the latest one issued. `status: none` (every other field null): the listing has no certificate in force and none
    was ever issued. """
    connector: None | str | Unset = UNSET
    """ The catalogued connector this connection runs (GET /connectors), or null. """
    connector_version: None | str | Unset = UNSET
    """ The connector version it runs: set on create (an exact version, or latest resolved then) and changed only by
    an explicit upgrade (PATCH). A running connection never moves to a newer version by itself. """
    contained_at: datetime.datetime | Unset = UNSET
    """ Present while Tubebe security contains the connection: every write naming it in Tubebe-Connection, every
    message, attempt and exception recorded on it, and every change to it is refused (403 connection_contained).
    Reads stay open. """
    probation_until: datetime.datetime | None | Unset = UNSET
    """ A new connection is on probation for its first 30 days: writes through it run at a lower limit (429
    probation_rate_limited, the detail says when to retry). Null for none. """
    probation_limit: ConnectionProbationLimit | Unset = UNSET
    """ The limit writes through the connection run at while it is on probation: the default (2 per second with a
    burst of 30), or one Tubebe staff set for this connection (an agreed first import, or a connection under watch).
    It never raises your organisation's ordinary rate limit. """
    connector_deprecation: ConnectorDeprecation | None | Unset = UNSET
    """ The notice of a deprecated pinned version (at least twelve months before it expires), or null. """
    idle_pause: ConnectionIdlePause | Unset = UNSET
    """ The connection's dormancy (R-5), present only while connect_idle_pause_enabled is on for your organisation
    (off in the sandbox and in production). A connection with no activity for warn_after_days (50) is warned (an
    e-mail to your organisation's Admins); after pause_after_days (60), and never sooner than 10 days after the
    warning, Tubebe pauses it: its connector stops polling and syncing. Nothing is deleted, writes naming it are
    still accepted and nothing is charged for the time it is paused. An Admin resumes it (POST
    /connections/{id}/resume). Activity is a document recorded for the connection, a sync it reported with
    last_sync_documents above 0, or a successful write naming it in Tubebe-Connection; reads and sync passes that
    found nothing are not activity. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.connector_deprecation import ConnectorDeprecation
        from ..models.credential_ref import CredentialRef

        id = self.id

        object_ = self.object_

        system_type: str = self.system_type

        vendor = self.vendor

        display_name = self.display_name

        status: str = self.status

        last_sync_at: None | str
        if isinstance(self.last_sync_at, datetime.datetime):
            last_sync_at = self.last_sync_at.isoformat()
        else:
            last_sync_at = self.last_sync_at

        last_sync_status: None | str
        if (
            isinstance(self.last_sync_status, str)
            or isinstance(self.last_sync_status, str)
            or isinstance(self.last_sync_status, str)
        ):
            last_sync_status = self.last_sync_status
        else:
            last_sync_status = self.last_sync_status

        credential_ref: dict[str, Any] | None
        if isinstance(self.credential_ref, CredentialRef):
            credential_ref = self.credential_ref.to_dict()
        else:
            credential_ref = self.credential_ref

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        disabled_reason = self.disabled_reason

        disabled_at: str | Unset = UNSET
        if not isinstance(self.disabled_at, Unset):
            disabled_at = self.disabled_at.isoformat()

        partner_listing_id: None | str | Unset
        if isinstance(self.partner_listing_id, Unset):
            partner_listing_id = UNSET
        else:
            partner_listing_id = self.partner_listing_id

        certificate: dict[str, Any] | Unset = UNSET
        if not isinstance(self.certificate, Unset):
            certificate = self.certificate.to_dict()

        connector: None | str | Unset
        if isinstance(self.connector, Unset):
            connector = UNSET
        else:
            connector = self.connector

        connector_version: None | str | Unset
        if isinstance(self.connector_version, Unset):
            connector_version = UNSET
        else:
            connector_version = self.connector_version

        contained_at: str | Unset = UNSET
        if not isinstance(self.contained_at, Unset):
            contained_at = self.contained_at.isoformat()

        probation_until: None | str | Unset
        if isinstance(self.probation_until, Unset):
            probation_until = UNSET
        elif isinstance(self.probation_until, datetime.datetime):
            probation_until = self.probation_until.isoformat()
        else:
            probation_until = self.probation_until

        probation_limit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.probation_limit, Unset):
            probation_limit = self.probation_limit.to_dict()

        connector_deprecation: dict[str, Any] | None | Unset
        if isinstance(self.connector_deprecation, Unset):
            connector_deprecation = UNSET
        elif isinstance(self.connector_deprecation, ConnectorDeprecation):
            connector_deprecation = self.connector_deprecation.to_dict()
        else:
            connector_deprecation = self.connector_deprecation

        idle_pause: dict[str, Any] | Unset = UNSET
        if not isinstance(self.idle_pause, Unset):
            idle_pause = self.idle_pause.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "system_type": system_type,
                "vendor": vendor,
                "display_name": display_name,
                "status": status,
                "last_sync_at": last_sync_at,
                "last_sync_status": last_sync_status,
                "credential_ref": credential_ref,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if disabled_reason is not UNSET:
            field_dict["disabled_reason"] = disabled_reason
        if disabled_at is not UNSET:
            field_dict["disabled_at"] = disabled_at
        if partner_listing_id is not UNSET:
            field_dict["partner_listing_id"] = partner_listing_id
        if certificate is not UNSET:
            field_dict["certificate"] = certificate
        if connector is not UNSET:
            field_dict["connector"] = connector
        if connector_version is not UNSET:
            field_dict["connector_version"] = connector_version
        if contained_at is not UNSET:
            field_dict["contained_at"] = contained_at
        if probation_until is not UNSET:
            field_dict["probation_until"] = probation_until
        if probation_limit is not UNSET:
            field_dict["probation_limit"] = probation_limit
        if connector_deprecation is not UNSET:
            field_dict["connector_deprecation"] = connector_deprecation
        if idle_pause is not UNSET:
            field_dict["idle_pause"] = idle_pause

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.connection_certificate import (
            ConnectionCertificate,
        )
        from ..models.connection_idle_pause import ConnectionIdlePause
        from ..models.connection_probation_limit import (
            ConnectionProbationLimit,
        )
        from ..models.connector_deprecation import ConnectorDeprecation
        from ..models.credential_ref import CredentialRef

        d = dict(src_dict)
        id = d.pop("id")

        object_ = cast(Literal["connection"], d.pop("object"))
        if object_ != "connection":
            raise ValueError(f"object must match const 'connection', got '{object_}'")

        system_type = check_connection_system_type(d.pop("system_type"))

        vendor = d.pop("vendor")

        display_name = d.pop("display_name")

        status = check_connection_status(d.pop("status"))

        def _parse_last_sync_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sync_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_sync_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_sync_at = _parse_last_sync_at(d.pop("last_sync_at"))

        def _parse_last_sync_status(
            data: object,
        ) -> (
            ConnectionLastSyncStatusType1
            | ConnectionLastSyncStatusType2Type1
            | ConnectionLastSyncStatusType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sync_status_type_1 = check_connection_last_sync_status_type_1(data)

                return last_sync_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sync_status_type_2_type_1 = (
                    check_connection_last_sync_status_type_2_type_1(data)
                )

                return last_sync_status_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sync_status_type_3_type_1 = (
                    check_connection_last_sync_status_type_3_type_1(data)
                )

                return last_sync_status_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ConnectionLastSyncStatusType1
                | ConnectionLastSyncStatusType2Type1
                | ConnectionLastSyncStatusType3Type1
                | None,
                data,
            )

        last_sync_status = _parse_last_sync_status(d.pop("last_sync_status"))

        def _parse_credential_ref(data: object) -> CredentialRef | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credential_ref_type_0 = CredentialRef.from_dict(data)

                return credential_ref_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CredentialRef | None, data)

        credential_ref = _parse_credential_ref(d.pop("credential_ref"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        disabled_reason = d.pop("disabled_reason", UNSET)

        _disabled_at = d.pop("disabled_at", UNSET)
        disabled_at: datetime.datetime | Unset
        if isinstance(_disabled_at, Unset):
            disabled_at = UNSET
        else:
            disabled_at = datetime.datetime.fromisoformat(_disabled_at)

        def _parse_partner_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_listing_id = _parse_partner_listing_id(
            d.pop("partner_listing_id", UNSET)
        )

        _certificate = d.pop("certificate", UNSET)
        certificate: ConnectionCertificate | Unset
        if isinstance(_certificate, Unset):
            certificate = UNSET
        else:
            certificate = ConnectionCertificate.from_dict(_certificate)

        def _parse_connector(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connector = _parse_connector(d.pop("connector", UNSET))

        def _parse_connector_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connector_version = _parse_connector_version(d.pop("connector_version", UNSET))

        _contained_at = d.pop("contained_at", UNSET)
        contained_at: datetime.datetime | Unset
        if isinstance(_contained_at, Unset):
            contained_at = UNSET
        else:
            contained_at = datetime.datetime.fromisoformat(_contained_at)

        def _parse_probation_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                probation_until_type_0 = datetime.datetime.fromisoformat(data)

                return probation_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        probation_until = _parse_probation_until(d.pop("probation_until", UNSET))

        _probation_limit = d.pop("probation_limit", UNSET)
        probation_limit: ConnectionProbationLimit | Unset
        if isinstance(_probation_limit, Unset):
            probation_limit = UNSET
        else:
            probation_limit = ConnectionProbationLimit.from_dict(_probation_limit)

        def _parse_connector_deprecation(
            data: object,
        ) -> ConnectorDeprecation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                connector_deprecation_type_0 = ConnectorDeprecation.from_dict(data)

                return connector_deprecation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectorDeprecation | None | Unset, data)

        connector_deprecation = _parse_connector_deprecation(
            d.pop("connector_deprecation", UNSET)
        )

        _idle_pause = d.pop("idle_pause", UNSET)
        idle_pause: ConnectionIdlePause | Unset
        if isinstance(_idle_pause, Unset):
            idle_pause = UNSET
        else:
            idle_pause = ConnectionIdlePause.from_dict(_idle_pause)

        connection = cls(
            id=id,
            object_=object_,
            system_type=system_type,
            vendor=vendor,
            display_name=display_name,
            status=status,
            last_sync_at=last_sync_at,
            last_sync_status=last_sync_status,
            credential_ref=credential_ref,
            created_at=created_at,
            updated_at=updated_at,
            disabled_reason=disabled_reason,
            disabled_at=disabled_at,
            partner_listing_id=partner_listing_id,
            certificate=certificate,
            connector=connector,
            connector_version=connector_version,
            contained_at=contained_at,
            probation_until=probation_until,
            probation_limit=probation_limit,
            connector_deprecation=connector_deprecation,
            idle_pause=idle_pause,
        )

        connection.additional_properties = d
        return connection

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
