"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.models.metadata

Purpose
-------

System metadata shared by domain entities.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any


@dataclass(slots=True)
class Metadata:
    """
    System metadata attached to an entity.
    """

    author: str = ""

    source: str = ""

    version: str = "1.0"

    created_by: str = "Knowledge Builder"

    created_at: datetime = field(
        default_factory=lambda: datetime.now(UTC)
    )

    updated_at: datetime = field(
        default_factory=lambda: datetime.now(UTC)
    )

    custom_attributes: dict[str, Any] = field(default_factory=dict)

    def touch(self) -> None:
        """
        Update modification timestamp.
        """
        self.updated_at = datetime.now(UTC)

    def set_attribute(self, key: str, value: Any) -> None:
        self.custom_attributes[key] = value

    def get_attribute(self, key: str, default: Any = None) -> Any:
        return self.custom_attributes.get(key, default)