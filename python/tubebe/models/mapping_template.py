# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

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

from ..models.mapping_template_direction import (
    MappingTemplateDirection,
    check_mapping_template_direction,
)

if TYPE_CHECKING:
    from ..models.mapping_template_certification import MappingTemplateCertification
    from ..models.mapping_template_code_lists_item import MappingTemplateCodeListsItem
    from ..models.mapping_template_coverage import MappingTemplateCoverage
    from ..models.mapping_template_data_classes import MappingTemplateDataClasses
    from ..models.mapping_template_deprecation_type_0 import (
        MappingTemplateDeprecationType0,
    )
    from ..models.mapping_template_fields_item import MappingTemplateFieldsItem
    from ..models.mapping_template_target import MappingTemplateTarget


T = TypeVar("T", bound="MappingTemplate")


@_attrs_define
class MappingTemplate:
    """One version of a template in Tubebe's own mapping library, with its reports. Nothing here is per organisation: a
    connection's partner profile, messages and exceptions show how it runs for you.

    """

    object_: Literal["mapping_template"]
    template: str
    """ Its exact reference: <system>/<object>/<in|out>@<semver>. """
    name: str
    """ Its permanent name: <system>/<object>/<in|out>. """
    version: str
    title: str
    direction: MappingTemplateDirection
    canonical_document: str
    """ The Tubebe document it maps (order, invoice, ...). Clients must tolerate new values. """
    triggers: list[str]
    """ Outbound: the events that send it. """
    target: MappingTemplateTarget
    deprecation: MappingTemplateDeprecationType0 | None
    fields: list[MappingTemplateFieldsItem]
    """ The field map, flattened: a line field's paths carry its group with []. """
    code_lists: list[MappingTemplateCodeListsItem]
    coverage: MappingTemplateCoverage
    data_classes: MappingTemplateDataClasses
    certification: MappingTemplateCertification
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.mapping_template_deprecation_type_0 import (
            MappingTemplateDeprecationType0,
        )

        object_ = self.object_

        template = self.template

        name = self.name

        version = self.version

        title = self.title

        direction: str = self.direction

        canonical_document = self.canonical_document

        triggers = self.triggers

        target = self.target.to_dict()

        deprecation: dict[str, Any] | None
        if isinstance(self.deprecation, MappingTemplateDeprecationType0):
            deprecation = self.deprecation.to_dict()
        else:
            deprecation = self.deprecation

        fields = []
        for fields_item_data in self.fields:
            fields_item = fields_item_data.to_dict()
            fields.append(fields_item)

        code_lists = []
        for code_lists_item_data in self.code_lists:
            code_lists_item = code_lists_item_data.to_dict()
            code_lists.append(code_lists_item)

        coverage = self.coverage.to_dict()

        data_classes = self.data_classes.to_dict()

        certification = self.certification.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "template": template,
                "name": name,
                "version": version,
                "title": title,
                "direction": direction,
                "canonical_document": canonical_document,
                "triggers": triggers,
                "target": target,
                "deprecation": deprecation,
                "fields": fields,
                "code_lists": code_lists,
                "coverage": coverage,
                "data_classes": data_classes,
                "certification": certification,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.mapping_template_certification import (
            MappingTemplateCertification,
        )
        from ..models.mapping_template_code_lists_item import (
            MappingTemplateCodeListsItem,
        )
        from ..models.mapping_template_coverage import (
            MappingTemplateCoverage,
        )
        from ..models.mapping_template_data_classes import (
            MappingTemplateDataClasses,
        )
        from ..models.mapping_template_deprecation_type_0 import (
            MappingTemplateDeprecationType0,
        )
        from ..models.mapping_template_fields_item import (
            MappingTemplateFieldsItem,
        )
        from ..models.mapping_template_target import (
            MappingTemplateTarget,
        )

        d = dict(src_dict)
        object_ = cast(Literal["mapping_template"], d.pop("object"))
        if object_ != "mapping_template":
            raise ValueError(
                f"object must match const 'mapping_template', got '{object_}'"
            )

        template = d.pop("template")

        name = d.pop("name")

        version = d.pop("version")

        title = d.pop("title")

        direction = check_mapping_template_direction(d.pop("direction"))

        canonical_document = d.pop("canonical_document")

        triggers = cast(list[str], d.pop("triggers"))

        target = MappingTemplateTarget.from_dict(d.pop("target"))

        def _parse_deprecation(data: object) -> MappingTemplateDeprecationType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                deprecation_type_0 = MappingTemplateDeprecationType0.from_dict(data)

                return deprecation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MappingTemplateDeprecationType0 | None, data)

        deprecation = _parse_deprecation(d.pop("deprecation"))

        fields = []
        _fields = d.pop("fields")
        for fields_item_data in _fields:
            fields_item = MappingTemplateFieldsItem.from_dict(fields_item_data)

            fields.append(fields_item)

        code_lists = []
        _code_lists = d.pop("code_lists")
        for code_lists_item_data in _code_lists:
            code_lists_item = MappingTemplateCodeListsItem.from_dict(
                code_lists_item_data
            )

            code_lists.append(code_lists_item)

        coverage = MappingTemplateCoverage.from_dict(d.pop("coverage"))

        data_classes = MappingTemplateDataClasses.from_dict(d.pop("data_classes"))

        certification = MappingTemplateCertification.from_dict(d.pop("certification"))

        mapping_template = cls(
            object_=object_,
            template=template,
            name=name,
            version=version,
            title=title,
            direction=direction,
            canonical_document=canonical_document,
            triggers=triggers,
            target=target,
            deprecation=deprecation,
            fields=fields,
            code_lists=code_lists,
            coverage=coverage,
            data_classes=data_classes,
            certification=certification,
        )

        mapping_template.additional_properties = d
        return mapping_template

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
