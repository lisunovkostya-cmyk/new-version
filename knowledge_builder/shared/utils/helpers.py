"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
shared.utils.helpers

Purpose
-------

General helper functions used across the project.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def ensure_not_none(value: T | None, name: str) -> T:
    """
    Ensure that a value is not None.

    Parameters
    ----------
    value
        Value to check.

    name
        Variable name.

    Returns
    -------
    T

    Raises
    ------
    ValueError
    """

    if value is None:
        raise ValueError(f"{name} cannot be None.")

    return value


def ensure(condition: bool, message: str) -> None:
    """
    Validate arbitrary condition.
    """

    if not condition:
        raise ValueError(message)