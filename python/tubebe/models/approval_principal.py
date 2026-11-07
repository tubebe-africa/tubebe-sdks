# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.action_class import ActionClass, check_action_class
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApprovalPrincipal")


@_attrs_define
class ApprovalPrincipal:
    """Who acted: the OAuth client and the token subject. At Entry every caller is an API client of the organisation (a
    machine identity); human users arrive with Tubebe ID roles (Stage 11).

    """

    client_id: str
    subject: str
    """ The token subject (a service account at Entry). """
    agent: bool
    """ true for an AI agent credential (one carrying ai_class_ceiling). """
    ai_class_ceiling: ActionClass | None | Unset = UNSET
    """ The agent credential's ceiling (DS-064); null for other credentials. """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        subject = self.subject

        agent = self.agent

        ai_class_ceiling: None | str | Unset
        if isinstance(self.ai_class_ceiling, Unset):
            ai_class_ceiling = UNSET
        elif isinstance(self.ai_class_ceiling, str):
            ai_class_ceiling = self.ai_class_ceiling
        else:
            ai_class_ceiling = self.ai_class_ceiling

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "client_id": client_id,
                "subject": subject,
                "agent": agent,
            }
        )
        if ai_class_ceiling is not UNSET:
            field_dict["ai_class_ceiling"] = ai_class_ceiling

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        client_id = d.pop("client_id")

        subject = d.pop("subject")

        agent = d.pop("agent")

        def _parse_ai_class_ceiling(data: object) -> ActionClass | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ai_class_ceiling_type_0 = check_action_class(data)

                return ai_class_ceiling_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActionClass | None | Unset, data)

        ai_class_ceiling = _parse_ai_class_ceiling(d.pop("ai_class_ceiling", UNSET))

        approval_principal = cls(
            client_id=client_id,
            subject=subject,
            agent=agent,
            ai_class_ceiling=ai_class_ceiling,
        )

        approval_principal.additional_properties = d
        return approval_principal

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
