"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.models.relation

Purpose
-------

Represents a relationship between two concepts in the knowledge graph.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from dataclasses import dataclass, field

from domain.enums import RelationType
from domain.models.identifier import Identifier
from domain.models.metadata import Metadata


@dataclass(slots=True)
class Relation:
    """
    Relationship between two concepts.
    """

    identifier: Identifier = field(default_factory=Identifier)

    metadata: Metadata = field(default_factory=Metadata)

    source: str = ""

    target: str = ""

    relation_type: RelationType = RelationType.RELATED_TO

    weight: float = 1.0

    directed: bool = True

    enabled: bool = True

    def validate(self) -> bool:
        """
        Validate relation integrity.
        """

        if not self.source:
            return False

        if not self.target:
            return False

        if self.source == self.target:
            return False

        if self.weight < 0:
            return False

        return True

    def __str__(self) -> str:
        return (
            f"{self.source} "
            f"-[{self.relation_type.value}]-> "
            f"{self.target}"
        )