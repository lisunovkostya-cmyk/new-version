"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.graph.fact

Purpose
-------
Defines the Fact object used by the Knowledge Graph.

A fact represents a semantic statement in the form:

    Subject -- Predicate --> Object

Unlike an Edge, a Fact is a logical assertion that may have a confidence
score and additional semantic metadata.
===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from domain.models.identifier import Identifier
from domain.models.metadata import Metadata


@dataclass(slots=True)
class Fact:
    """
    Semantic fact represented as a subject–predicate–object triple.
    """

    # -------------------------------------------------------------------------
    # Identity
    # -------------------------------------------------------------------------

    identifier: Identifier = field(default_factory=Identifier)

    # -------------------------------------------------------------------------
    # Triple
    # -------------------------------------------------------------------------

    subject: str

    predicate: str

    object: str

    # -------------------------------------------------------------------------
    # Confidence
    # -------------------------------------------------------------------------

    confidence: float = 1.0

    # -------------------------------------------------------------------------
    # Additional data
    # -------------------------------------------------------------------------

    attributes: dict[str, Any] = field(default_factory=dict)

    metadata: Metadata = field(default_factory=Metadata)

    @property
    def id(self) -> str:
        """
        Backward-compatible identifier.
        """
        return str(self.identifier)

    @property
    def triple(self) -> tuple[str, str, str]:
        """
        Return the semantic triple.
        """
        return (
            self.subject,
            self.predicate,
            self.object,
        )

    def copy(self) -> "Fact":
        """
        Create a shallow copy of the fact.
        """
        return Fact(
            identifier=self.identifier,
            subject=self.subject,
            predicate=self.predicate,
            object=self.object,
            confidence=self.confidence,
            attributes=self.attributes.copy(),
            metadata=self.metadata,
        )