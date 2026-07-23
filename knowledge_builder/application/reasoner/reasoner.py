"""
Knowledge Builder Engine

reasoner.reasoner

Логический вывод знаний.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from models.graph import Graph
from models.relation import Relation
from models.relation import RelationType


@dataclass(slots=True)
class Inference:
    """
    Одно выведенное знание.
    """

    source: str

    target: str

    relation_type: RelationType

    confidence: float = 1.0

    reason: str = ""


@dataclass(slots=True)
class ReasonerResult:
    """
    Результат логического вывода.
    """

    inferred_relations: list[Inference] = field(default_factory=list)

    def add(self, inference: Inference) -> None:
        self.inferred_relations.append(inference)

    @property
    def count(self) -> int:
        return len(self.inferred_relations)


class Reasoner:
    """
    Логический вывод знаний.
    """

    def infer(self, graph: Graph) -> ReasonerResult:

        result = ReasonerResult()

        self._infer_transitive_is_a(graph, result)

        return result

    def _infer_transitive_is_a(
        self,
        graph: Graph,
        result: ReasonerResult,
    ) -> None:
        """
        Если

            A IS_A B
            B IS_A C

        то выводится

            A IS_A C
        """

        relations = [
            relation
            for relation in graph.relations
            if relation.relation_type == RelationType.IS_A
        ]

        existing = {
            (
                relation.source,
                relation.target,
            )
            for relation in relations
        }

        for left in relations:

            for right in relations:

                if left.target != right.source:
                    continue

                candidate = (
                    left.source,
                    right.target,
                )

                if candidate in existing:
                    continue

                if candidate[0] == candidate[1]:
                    continue

                result.add(
                    Inference(
                        source=left.source,
                        target=right.target,
                        relation_type=RelationType.IS_A,
                        confidence=1.0,
                        reason=(
                            "Transitive inference"
                        ),
                    )
                )