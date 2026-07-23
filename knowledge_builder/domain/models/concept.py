"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.models.concept

Purpose
-------

Base knowledge unit.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from dataclasses import dataclass, field

from domain.models.identifier import Identifier
from domain.models.metadata import Metadata
from domain.models.property import Property


@dataclass(slots=True)
class Concept:
    """
    Base knowledge entity.

    Examples
    --------
    • noun
    • verb
    • grammar rule
    • lesson
    • module
    • topic
    • mathematical theorem
    • chemistry reaction
    • programming concept
    """

    identifier: Identifier = field(default_factory=Identifier)

    metadata: Metadata = field(default_factory=Metadata)

    properties: list[Property] = field(default_factory=list)

    aliases: list[str] = field(default_factory=list)

    notes: list[str] = field(default_factory=list)

    enabled: bool = True

    archived: bool = False

    def add_property(self, prop: Property) -> None:
        """Add property."""
        self.properties.append(prop)

    def remove_property(self, name: str) -> bool:
        """Remove property by name."""

        for prop in self.properties:
            if prop.name == name:
                self.properties.remove(prop)
                return True

        return False

    def get_property(self, name: str) -> Property | None:
        """Get property by name."""

        for prop in self.properties:
            if prop.name == name:
                return prop

        return None

    def has_property(self, name: str) -> bool:
        """Check whether property exists."""
        return self.get_property(name) is not None

    def add_alias(self, alias: str) -> None:
        """Add alias."""

        if alias not in self.aliases:
            self.aliases.append(alias)

    def add_note(self, note: str) -> None:
        """Add note."""
        self.notes.append(note)

    def enable(self) -> None:
        """Enable concept."""
        self.enabled = True

    def disable(self) -> None:
        """Disable concept."""
        self.enabled = False

    def archive(self) -> None:
        """Archive concept."""
        self.archived = True

    def restore(self) -> None:
        """Restore archived concept."""
        self.archived = False

    def validate(self) -> bool:
        """Validate concept."""

        if self.archived and self.enabled:
            return False

        for prop in self.properties:
            if hasattr(prop, "validate") and not prop.validate():
                return False

        return True