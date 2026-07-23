"""text"""
"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
shared.utils.text

Purpose
-------

Text helper utilities.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations


def normalize(text: str) -> str:
    """
    Normalize text.
    """

    return " ".join(text.strip().split())


def is_blank(text: str) -> bool:
    """
    Check whether string is empty.
    """

    return normalize(text) == ""