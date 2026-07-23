"""
Knowledge Builder Engine

core.validator

Проверка корректности Knowledge Graph.
"""

from __future__ import annotations

from dataclasses import dataclass

from models.graph import Graph

from .validation_result import ValidationResult


@dataclass(slots=True)
class ValidationResult:
    """
    Результат проверки графа.
    """

    valid: bool = True

    errors: list[str] = None

    warnings: list[str] = None

    def __post_init__(self) -> None:

        if self.errors is None:
            self.errors = []

        if self.warnings is None:
            self.warnings = []

    def add_error(self, message: str) -> None:
        self.valid = False
        self.errors.append(message)

    def add_warning(self, message: str) -> None:
        self.warnings.append(message)


class Validator:
    """
    Проверка структуры Knowledge Graph.
    """

    def __init__(self):
        self._rules = []

    def add_rule(self, rule):
        self._rules.append(rule)

    def validate(self, obj) -> ValidationResult:

        result = ValidationResult()

        for rule in self._rules:
            rule.validate(obj, result)

        return result

    

    def validate(self, graph: Graph) -> ValidationResult:

        result = ValidationResult()

        self._validate_concepts(graph, result)

        self._validate_relations(graph, result)

        self._validate_properties(graph, result)

        return result

    def _validate_concepts(
        self,
        graph: Graph,
        result: ValidationResult,
    ) -> None:

        for concept in graph.concepts.values():

            if not concept.validate():

                result.add_error(
                    f"Invalid concept: {concept.identifier.id}"
                )

    def _validate_relations(
        self,
        graph: Graph,
        result: ValidationResult,
    ) -> None:

        for relation in graph.relations:

            if not relation.validate():

                result.add_error(
                    f"Invalid relation: {relation}"
                )

            if relation.source not in graph.concepts:

                result.add_error(
                    f"Unknown source: {relation.source}"
                )

            if relation.target not in graph.concepts:

                result.add_error(
                    f"Unknown target: {relation.target}"
                )

    def _validate_properties(
        self,
        graph: Graph,
        result: ValidationResult,
    ) -> None:

        for concept in graph.concepts.values():

            for prop in concept.properties:

                if not prop.validate():

                    result.add_error(
                        f"Invalid property '{prop.name}' "
                        f"in concept {concept.identifier.id}"
                    )