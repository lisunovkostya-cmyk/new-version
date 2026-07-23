"""
Knowledge Builder Engine

core.build_context

Контекст выполнения Pipeline.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from compiler.compiler import CompiledGraph
from core.validator import ValidationResult
from models.graph import Graph
from reasoner.reasoner import ReasonerResult
from semantic.semantic import SemanticResult


@dataclass(slots=True)
class BuildContext:
    """
    Общий контекст выполнения сборки.
    """

    source: Path | None = None

    graph: Graph | None = None

    validation: ValidationResult | None = None

    semantic: SemanticResult | None = None

    reasoning: ReasonerResult | None = None

    compiled: CompiledGraph | None = None

    metadata: dict[str, Any] = field(default_factory=dict)

    diagnostics: list[str] = field(default_factory=list)

    errors: list[str] = field(default_factory=list)

    warnings: list[str] = field(default_factory=list)

    def add_error(self, message: str) -> None:
        self.errors.append(message)

    def add_warning(self, message: str) -> None:
        self.warnings.append(message)

    def add_diagnostic(self, message: str) -> None:
        self.diagnostics.append(message)