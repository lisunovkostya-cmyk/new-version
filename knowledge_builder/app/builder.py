"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
builder.builder

Purpose
-------
High-level facade for the Knowledge Builder.

The Builder coordinates the complete build process:

    Project
        │
        ▼
     Loader
        │
        ▼
    BuildContext
        │
        ▼
     Pipeline
        │
        ▼
     Compiler
        │
        ▼
    Export Structure

===============================================================================
"""
"""
Knowledge Builder Engine

builder.builder

Главная точка входа в систему.
"""

from __future__ import annotations

from pathlib import Path

from loader.loader import Loader
from pipeline.pipeline import Pipeline
from pipeline.pipeline import PipelineResult


class Builder:
    """
    Главный класс Knowledge Builder Engine.
    """

    def __init__(self) -> None:

        self.loader = Loader()

        self.pipeline = Pipeline()

    def build(
        self,
        source: str | Path,
        save: bool = False,
    ) -> PipelineResult:
        """
        Полностью построить граф знаний.
        """

        graph = self.loader.load(source)

        return self.pipeline.run(
            graph,
            save=save,
        )