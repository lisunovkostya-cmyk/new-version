"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
builder.loader

Purpose
-------
Project loader.

The Loader is responsible for preparing the BuildContext before the build
pipeline starts.

Responsibilities
----------------
- validate project location;
- create BuildContext;
- load configuration;
- initialize runtime state.

The Loader does not perform validation, semantic analysis, reasoning,
or compilation.

===============================================================================
"""

from __future__ import annotations

from pathlib import Path

from builder.context import BuildContext

__all__ = [
    "Loader",
]


class Loader:
    """
    Project loader.
    """

    # =========================================================================
    # Public API
    # =========================================================================

    def load(
        self,
        project_root: str | Path,
    ) -> BuildContext:
        """
        Load a project into a BuildContext.
        """

        root = Path(project_root).resolve()

        if not root.exists():
            raise FileNotFoundError(
                f"Project directory does not exist: {root}"
            )

        if not root.is_dir():
            raise NotADirectoryError(
                f"{root} is not a directory."
            )

        context = BuildContext()

        context.set_root(root)

        self._load_config(context)

        return context

    # =========================================================================
    # Internal
    # =========================================================================

    def _load_config(
        self,
        context: BuildContext,
    ) -> None:
        """
        Load project configuration.

        Placeholder implementation.
        """

        context.config = {}