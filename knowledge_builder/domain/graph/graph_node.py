"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.graph.node

Purpose
-------
Generic graph node used by the Knowledge Graph.
===============================================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from domain.enums import NodeType
from domain.models.identifier import Identifier
from domain.models.metadata import Metadata


@dataclass(slots=True)
class Node:
    """
    Generic graph node.
    """

    identifier: Identifier = field(default_factory=Identifier)

    type: NodeType = NodeType.CONCEPT

    label: str | None = None

    attributes: dict[str, Any] = field(default_factory=dict)

    metadata: Metadata = field(default_factory=Metadata)

    source: str | None = None

    @property
    def id(self) -> str:
        """
        Backward-compatible string identifier.
        """
        return str(self.identifier)

    @property
    def display_name(self) -> str:
        return self.label or self.id

    def get(self, key: str, default: Any = None) -> Any:
        return self.attributes.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self.attributes[key] = value

    def has(self, key: str) -> bool:
        return key in self.attributes

    def copy(self) -> "Node":
        return Node(
            identifier=self.identifier,
            type=self.type,
            label=self.label,
            attributes=self.attributes.copy(),
            metadata=self.metadata,
            source=self.source,
        )