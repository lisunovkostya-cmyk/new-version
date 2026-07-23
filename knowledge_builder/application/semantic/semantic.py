"""
Knowledge Builder Engine

semantic.semantic

Семантический анализ Knowledge Graph.
"""

from __future__ import annotations

from dataclasses import dataclass

from models.graph import Graph
from models.relation import RelationType


@dataclass(slots=True)
class SemanticIssue:
    """
    Семантическая проблема.
    """

    severity: str
    message: str


@dataclass(slots=True)
class SemanticResult:
    """
    Результат семантического анализа.
    """

    issues: list[SemanticIssue]

    def __init__(self) -> None:
        self.issues = []

    @property
    def valid(self) -> bool:
        return len(self.issues) == 0

    def add(
        self,
        severity: str,
        message: str,
    ) -> None:
        self.issues.append(
            SemanticIssue(severity, message)
        )


class Semantic:
    """
    Семантический анализ графа знаний.
    """

    def analyze(self, graph: Graph) -> SemanticResult:

        result = SemanticResult()

        self._check_orphans(graph, result)

        self._check_duplicate_relations(
            graph,
            result,
        )

        self._check_is_a_cycles(
            graph,
            result,
        )

        return result

    def _check_orphans(
        self,
        graph: Graph,
        result: SemanticResult,
    ) -> None:
        """
        Концепты без единой связи.
        """

        for concept in graph.concepts.values():

            relations = graph.get_relations(
                concept.identifier.id
            )

            if not relations:

                result.add(
                    "warning",
                    f"Orphan concept: "
                    f"{concept.identifier.id}",
                )

    def _check_duplicate_relations(
        self,
        graph: Graph,
        result: SemanticResult,
    ) -> None:

        seen = set()

        for relation in graph.relations:

            key = (
                relation.source,
                relation.target,
                relation.relation_type,
            )

            if key in seen:

                result.add(
                    "warning",
                    f"Duplicate relation: {relation}",
                )

            seen.add(key)

    def _check_is_a_cycles(
        self,
        graph: Graph,
        result: SemanticResult,
    ) -> None:
        """
        Простая проверка циклов
        IS_A.
        """

        for relation in graph.relations:

            if relation.relation_type != RelationType.IS_A:
                continue

            if relation.source == relation.target:

                result.add(
                    "error",
                    f"IS_A cycle: {relation}",
                )