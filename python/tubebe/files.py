# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""Uploading delivery evidence (POST /files) with the right content type.

The generated ``tubebe.api.movement.upload_file`` always labels the body ``image/png`` (the generator cannot tell
JPEG and PNG apart, both being binary); these helpers send the type you give.
"""

from __future__ import annotations

import io
from typing import Any, Literal

from .api.movement import upload_file as _op
from .client import AuthenticatedClient
from .models.stored_file import StoredFile
from .types import UNSET, File, Response, Unset

ImageType = Literal["image/jpeg", "image/png"]
Purpose = Literal["delivery_photo", "delivery_signature"]


def _kwargs(content: bytes, content_type: ImageType, purpose: Purpose, idempotency_key: str | Unset) -> dict[str, Any]:
    if content_type not in ("image/jpeg", "image/png"):
        raise ValueError("content_type must be image/jpeg or image/png")
    kwargs = _op._get_kwargs(body=File(payload=io.BytesIO(content)), purpose=purpose, idempotency_key=idempotency_key)
    kwargs["content"] = bytes(content)
    kwargs["headers"]["Content-Type"] = content_type
    return kwargs


def upload_file_detailed(
    *,
    client: AuthenticatedClient,
    content: bytes,
    content_type: ImageType,
    purpose: Purpose,
    idempotency_key: str | Unset = UNSET,
) -> Response[StoredFile]:
    """Upload a delivery photo or signature; the response with headers."""
    response = client.get_httpx_client().request(**_kwargs(content, content_type, purpose, idempotency_key))
    return _op._build_response(client=client, response=response)


def upload_file(
    *,
    client: AuthenticatedClient,
    content: bytes,
    content_type: ImageType,
    purpose: Purpose,
    idempotency_key: str | Unset = UNSET,
) -> StoredFile:
    """Upload a delivery photo or signature (JPEG or PNG, at most 2 MiB); cite its ``id`` in the delivery proof."""
    parsed = upload_file_detailed(
        client=client, content=content, content_type=content_type, purpose=purpose, idempotency_key=idempotency_key
    ).parsed
    assert parsed is not None  # errors raise ApiError; an undocumented status raises UnexpectedStatus
    return parsed


async def aupload_file(
    *,
    client: AuthenticatedClient,
    content: bytes,
    content_type: ImageType,
    purpose: Purpose,
    idempotency_key: str | Unset = UNSET,
) -> StoredFile:
    """``upload_file`` for asyncio."""
    response = await client.get_async_httpx_client().request(**_kwargs(content, content_type, purpose, idempotency_key))
    parsed = _op._build_response(client=client, response=response).parsed
    assert parsed is not None
    return parsed
