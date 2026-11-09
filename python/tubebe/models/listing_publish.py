# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from typing_extensions import Self

from ..models.listing_publish_acceptance_method import (
    ListingPublishAcceptanceMethod,
    check_listing_publish_acceptance_method,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListingPublish")


@_attrs_define
class ListingPublish:
    """Publishing accepts the Tubebe Partner Directory notice for this listing (agreement register gap G-g): the person
    publishing names the current notice version, and Tubebe records who accepted which version, the SHA-256 of its text,
    how and when (append-only). An earlier or unknown version is refused (422 not_current).

    """

    revision_id: str
    """ An approved revision of this listing. """
    directory_notice_version: str
    """ The Partner Directory notice accepted by publishing; must be the current version, directory-
    notice-v2-2026-10-28. """
    directory_notice_text_sha256: str | Unset = UNSET
    """ Optional. The SHA-256 (lowercase hex) of the notice text shown; refused (not_current) when it is not the
    current text's. """
    acceptance_method: ListingPublishAcceptanceMethod | Unset = "api"
    """ How the notice was accepted. checkbox+button for the Workspace's unticked box and Publish button; api
    otherwise. """

    def to_dict(self) -> dict[str, Any]:
        revision_id = self.revision_id

        directory_notice_version = self.directory_notice_version

        directory_notice_text_sha256 = self.directory_notice_text_sha256

        acceptance_method: str | Unset = UNSET
        if not isinstance(self.acceptance_method, Unset):
            acceptance_method = self.acceptance_method

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "revision_id": revision_id,
                "directory_notice_version": directory_notice_version,
            }
        )
        if directory_notice_text_sha256 is not UNSET:
            field_dict["directory_notice_text_sha256"] = directory_notice_text_sha256
        if acceptance_method is not UNSET:
            field_dict["acceptance_method"] = acceptance_method

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        revision_id = d.pop("revision_id")

        directory_notice_version = d.pop("directory_notice_version")

        directory_notice_text_sha256 = d.pop("directory_notice_text_sha256", UNSET)

        _acceptance_method = d.pop("acceptance_method", UNSET)
        acceptance_method: ListingPublishAcceptanceMethod | Unset
        if isinstance(_acceptance_method, Unset):
            acceptance_method = UNSET
        else:
            acceptance_method = check_listing_publish_acceptance_method(
                _acceptance_method
            )

        listing_publish = cls(
            revision_id=revision_id,
            directory_notice_version=directory_notice_version,
            directory_notice_text_sha256=directory_notice_text_sha256,
            acceptance_method=acceptance_method,
        )

        return listing_publish
