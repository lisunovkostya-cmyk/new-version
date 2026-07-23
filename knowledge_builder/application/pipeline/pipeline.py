"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
builder.pipeline

Purpose
-------
Sequential build pipeline.

Coordinates execution of build stages.

Each stage receives the same BuildContext instance and is executed in
registration order.

===============================================================================
"""

from __future__ import annotations

from collections.abc import Iterator

from builder.context import BuildContext
from builder.stage import BuildStage

__all__ = [
    "Pipeline",
]


class Pipeline:
    """
    Sequential build pipeline.

    Executes registered build stages in the order they were added.
    """

    def __init__(self) -> None:
        """
        Initialize an empty build pipeline.
        """

        self._stages: list[BuildStage] = []

    # =========================================================================
    # Stage Management
    # =========================================================================

    def add(
        self,
        stage: BuildStage,
    ) -> Pipeline:
        """
        Register a build stage.

        Returns
        -------
        Pipeline
            This pipeline instance, enabling fluent chaining.
        """

        if not isinstance(stage, BuildStage):
            raise TypeError(
                f"{stage!r} is not a BuildStage instance."
            )

        self._stages.append(stage)

        return self

    def clear(self) -> None:
        """
        Remove all registered stages.
        """

        self._stages.clear()

    # =========================================================================
    # Execution
    # =========================================================================

    def run(
        self,
        context: BuildContext,
    ) -> BuildContext:
        """
        Execute all registered build stages.

        Parameters
        ----------
        context:
            Shared build context.

        Returns
        -------
        BuildContext
            The processed build context.
        """

        for stage in self._stages:
            stage.run(context)

        return context

    # =========================================================================
    # Collection Protocol
    # =========================================================================

    def __len__(self) -> int:
        """
        Return the number of registered stages.
        """

        return len(self._stages)

    def __iter__(self) -> Iterator[BuildStage]:
        """
        Iterate over registered stages.
        """

        return iter(self._stages)