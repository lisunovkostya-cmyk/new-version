"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
shared.utils.identifiers

Purpose
-------

Identifier generation utilities.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from uuid import uuid4


def uuid() -> str:
    """
    Generate UUID4 string.
    """

    return str(uuid4())