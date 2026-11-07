# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.problem_error_source import ProblemErrorSource, check_problem_error_source
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.problem_errors_item import ProblemErrorsItem


T = TypeVar("T", bound="Problem")


@_attrs_define
class Problem:
    """RFC 9457 problem details. Branch on `code`, never on `title` or `detail`."""

    type_: str
    title: str
    status: int
    code: str
    """ Stable, machine-readable error code. """
    detail: str | Unset = UNSET
    instance: str | Unset = UNSET
    request_id: str | Unset = UNSET
    errors: list[ProblemErrorsItem] | Unset = UNSET
    doc_url: str | Unset = UNSET
    """ The code's page in the error dictionary (the same as `type`; GET /errors lists every code). """
    suggested_action: str | Unset = UNSET
    """ What to do next, in plain words, from the error dictionary. Never branch on it. """
    error_source: ProblemErrorSource | Unset = UNSET
    """ Who must act. `tubebe`: fix the request or the data sent to Tubebe. `connection`: an integration
    connection's mapping, credentials or partner profile (`connection_id` names it). `source_system`: the ERP, WMS
    or store behind a connection, whose own code is in `source_code`. Clients may branch on `code` and
    `error_source`. """
    connection_id: str | Unset = UNSET
    """ The integration connection the problem was raised for (only when `error_source` is not `tubebe`). """
    source_code: str | Unset = UNSET
    """ The source system's own error code, verbatim (only when `error_source` is `source_system`). """
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        title = self.title

        status = self.status

        code = self.code

        detail = self.detail

        instance = self.instance

        request_id = self.request_id

        errors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = []
            for errors_item_data in self.errors:
                errors_item = errors_item_data.to_dict()
                errors.append(errors_item)

        doc_url = self.doc_url

        suggested_action = self.suggested_action

        error_source: str | Unset = UNSET
        if not isinstance(self.error_source, Unset):
            error_source = self.error_source

        connection_id = self.connection_id

        source_code = self.source_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "title": title,
                "status": status,
                "code": code,
            }
        )
        if detail is not UNSET:
            field_dict["detail"] = detail
        if instance is not UNSET:
            field_dict["instance"] = instance
        if request_id is not UNSET:
            field_dict["request_id"] = request_id
        if errors is not UNSET:
            field_dict["errors"] = errors
        if doc_url is not UNSET:
            field_dict["doc_url"] = doc_url
        if suggested_action is not UNSET:
            field_dict["suggested_action"] = suggested_action
        if error_source is not UNSET:
            field_dict["error_source"] = error_source
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if source_code is not UNSET:
            field_dict["source_code"] = source_code

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.problem_errors_item import ProblemErrorsItem

        d = dict(src_dict)
        type_ = d.pop("type")

        title = d.pop("title")

        status = d.pop("status")

        code = d.pop("code")

        detail = d.pop("detail", UNSET)

        instance = d.pop("instance", UNSET)

        request_id = d.pop("request_id", UNSET)

        _errors = d.pop("errors", UNSET)
        errors: list[ProblemErrorsItem] | Unset = UNSET
        if _errors is not UNSET:
            errors = []
            for errors_item_data in _errors:
                errors_item = ProblemErrorsItem.from_dict(errors_item_data)

                errors.append(errors_item)

        doc_url = d.pop("doc_url", UNSET)

        suggested_action = d.pop("suggested_action", UNSET)

        _error_source = d.pop("error_source", UNSET)
        error_source: ProblemErrorSource | Unset
        if isinstance(_error_source, Unset):
            error_source = UNSET
        else:
            error_source = check_problem_error_source(_error_source)

        connection_id = d.pop("connection_id", UNSET)

        source_code = d.pop("source_code", UNSET)

        problem = cls(
            type_=type_,
            title=title,
            status=status,
            code=code,
            detail=detail,
            instance=instance,
            request_id=request_id,
            errors=errors,
            doc_url=doc_url,
            suggested_action=suggested_action,
            error_source=error_source,
            connection_id=connection_id,
            source_code=source_code,
        )

        problem.additional_properties = d
        return problem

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
