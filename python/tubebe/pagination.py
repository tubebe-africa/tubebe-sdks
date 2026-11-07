# Copyright 2026 Tubebe Transport and Courier Services Ltd and contributors
# SPDX-License-Identifier: Apache-2.0
"""Cursor pagination over the list operations (``limit``, ``cursor``; pages of ``data``, ``has_more``, ``next_cursor``)."""

from __future__ import annotations

from collections.abc import AsyncIterator, Awaitable, Callable, Iterator, Sequence
from typing import Any, Protocol, TypeVar

from .exceptions import TubebeError
from .types import Unset

T_co = TypeVar("T_co", covariant=True)


class Page(Protocol[T_co]):
    """A page of a list operation, as the generated models (``OrderList``, ...) define it."""

    @property
    def data(self) -> Sequence[T_co]: ...

    @property
    def has_more(self) -> bool: ...

    @property
    def next_cursor(self) -> str | None | Unset: ...


def pages(fn: Callable[..., Page[T_co] | None], /, **kwargs: Any) -> Iterator[Page[T_co]]:
    """Every page of a list operation. ``fn`` is the operation's ``sync`` function; ``kwargs`` its arguments
    (``client=`` included; ``limit`` sets the page size)::

        for page in tubebe.pages(list_orders.sync, client=tb, status="accepted"):
            ...
    """
    while True:
        page = fn(**kwargs)
        if page is None:
            return
        yield page
        cursor = page.next_cursor
        if not page.has_more or not isinstance(cursor, str) or not cursor:
            return
        if cursor == kwargs.get("cursor"):
            raise TubebeError(f"next_cursor did not advance ({cursor})")
        kwargs["cursor"] = cursor


def paginate(fn: Callable[..., Page[T_co] | None], /, **kwargs: Any) -> Iterator[T_co]:
    """Every item of a list operation, page after page::

        for order in tubebe.paginate(list_orders.sync, client=tb, status="accepted"):
            print(order.id)
    """
    for page in pages(fn, **kwargs):
        yield from page.data


async def apages(fn: Callable[..., Awaitable[Page[T_co] | None]], /, **kwargs: Any) -> AsyncIterator[Page[T_co]]:
    """``pages`` for the operations' ``asyncio`` functions."""
    while True:
        page = await fn(**kwargs)
        if page is None:
            return
        yield page
        cursor = page.next_cursor
        if not page.has_more or not isinstance(cursor, str) or not cursor:
            return
        if cursor == kwargs.get("cursor"):
            raise TubebeError(f"next_cursor did not advance ({cursor})")
        kwargs["cursor"] = cursor


async def apaginate(fn: Callable[..., Awaitable[Page[T_co] | None]], /, **kwargs: Any) -> AsyncIterator[T_co]:
    """``paginate`` for the operations' ``asyncio`` functions::

        async for order in tubebe.apaginate(list_orders.asyncio, client=tb):
            ...
    """
    async for page in apages(fn, **kwargs):
        for item in page.data:
            yield item
