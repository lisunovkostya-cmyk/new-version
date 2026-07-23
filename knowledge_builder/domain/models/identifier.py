"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.models.identifier

Purpose
-------

Universal immutable identifier for domain entities.

Every domain object owns a unique identifier that remains unchanged
throughout its lifetime.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import UUID, uuid4


@dataclass(frozen=True, slots=True)
class Identifier:
    """
    Immutable entity identifier.

    Used by all domain entities, including:

    - Concept
    - Relation
    - Graph
    - Lesson
    - Module
    - Course
    - Exercise
    - Example
    """

    value: UUID = field(default_factory=uuid4)

    @property
    def hex(self) -> str:
        """
        Return the UUID as a hexadecimal string.
        """
        return self.value.hex

    def __str__(self) -> str:
        """
        Return the canonical UUID string.
        """
        return str(self.value)