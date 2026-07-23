"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
shared.utils.collections

Purpose
-------

Collection helper utilities.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")


def unique(items: Iterable[T]) -> list[T]:
    """
    Return unique items preserving order.
    """

    return list(dict.fromkeys(items))


def chunk(items: list[T], size: int) -> list[list[T]]:
    """
    Split list into chunks.
    """

    return [
        items[i:i + size]
        for i in range(0, len(items), size)
    ]