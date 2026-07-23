"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
builder.compiler

Purpose
-------
Compile the generated learning context into the final export structure.

The compiler assembles the final export data from the generated context.
It does not perform semantic analysis or reasoning.

===============================================================================
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any

__all__ = [
    "Compiler",
]


EXPORT_COLLECTIONS = (
    "courses",
    "modules",
    "lessons",
    "concepts",
    "views",
    "media",
)


EXPORT_TEMPLATE: dict[str, list[dict[str, Any]]] = {
    "courses": [],
    "modules": [],
    "lessons": [],
    "concepts": [],
    "relations": [],
    "exercises": [],
    "questions": [],
    "views": [],
    "media": [],
}


class Compiler:
    """
    Assemble the final export structure.
    """

    # =========================================================================
    # Public API
    # =========================================================================

    def compile(
        self,
        context: dict[str, Any],
    ) -> dict[str, list[dict[str, Any]]]:
        """
        Compile the generated context into the export structure.
        """

        result = deepcopy(EXPORT_TEMPLATE)

        self._copy_collections(
            context,
            result,
        )

        self._build_relations(result)

        self._build_exercises(result)

        return result

    # =========================================================================
    # Copy
    # =========================================================================

    def _copy_collections(
        self,
        context: dict[str, Any],
        result: dict[str, list[dict[str, Any]]],
    ) -> None:
        """
        Copy exported collections.
        """

        for collection in EXPORT_COLLECTIONS:

            result[collection] = deepcopy(
                context.get(
                    collection,
                    [],
                )
            )

    # =========================================================================
    # Relations
    # =========================================================================

    def _build_relations(
        self,
        result: dict[str, list[dict[str, Any]]],
    ) -> None:
        """
        Build generated relations.
        """

        for concept in result["concepts"]:

            if concept.get("category") != "pronoun":
                continue

            result["relations"].append(
                {
                    "_id": f"rel.{concept['_id']}",
                    "from": "grammar.subjects",
                    "to": concept["_id"],
                    "type": "contains",
                }
            )

    # =========================================================================
    # Exercises
    # =========================================================================

    def _build_exercises(
        self,
        result: dict[str, list[dict[str, Any]]],
    ) -> None:
        """
        Build generated exercises and questions.
        """

        for lesson in result["lessons"]:

            lesson_id = lesson["_id"]

            exercise_id = f"exercise.{lesson_id}"

            result["exercises"].append(
                {
                    "_id": exercise_id,
                    "lesson": lesson_id,
                    "type": "translation",
                }
            )

            result["questions"].append(
                {
                    "_id": f"question.{lesson_id}",
                    "lesson": lesson_id,
                    "type": "translation",
                    "view": "view.translation",
                    "random": True,
                }
            )