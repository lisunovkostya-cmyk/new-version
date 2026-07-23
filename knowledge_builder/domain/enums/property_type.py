"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.enums.property_type

Purpose
-------

Property types.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from enum import StrEnum


class PropertyType(StrEnum):

    TEXT = "text"

    NUMBER = "number"

    BOOLEAN = "boolean"

    DATE = "date"

    URL = "url"

    TAG = "tag"

    JSON = "json"