"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
builder.diagnostics

Purpose
-------
Diagnostic system for the Knowledge Builder.

Diagnostics are used to report errors, warnings and informational
messages during the build process.

Instead of raising exceptions everywhere, builders should record
diagnostics and allow the build process to continue whenever possible.

===============================================================================
"""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass
from enum import StrEnum

__all__ = [
    "DiagnosticSeverity",
    "Diagnostic",
    "DiagnosticManager",
]


class DiagnosticSeverity(StrEnum):
    """
    Diagnostic severity levels.
    """

    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


@dataclass(
    slots=True,
    frozen=True,
)
class Diagnostic:
    """
    Represents a single diagnostic message.
    """

    severity: DiagnosticSeverity
    code: str
    message: str
    source: str | None = None


class DiagnosticManager:
    """
    Stores diagnostics generated during the build process.
    """

    def __init__(self) -> None:

        self._items: list[Diagnostic] = []

    # =========================================================================
    # Add Diagnostics
    # =========================================================================

    def add(
        self,
        severity: DiagnosticSeverity,
        code: str,
        message: str,
        source: str | None = None,
    ) -> None:
        """
        Add a diagnostic.
        """

        self._items.append(
            Diagnostic(
                severity=severity,
                code=code,
                message=message,
                source=source,
            )
        )

    def error(
        self,
        code: str,
        message: str,
        source: str | None = None,
    ) -> None:
        """
        Add an error diagnostic.
        """

        self.add(
            DiagnosticSeverity.ERROR,
            code,
            message,
            source,
        )

    def warning(
        self,
        code: str,
        message: str,
        source: str | None = None,
    ) -> None:
        """
        Add a warning diagnostic.
        """

        self.add(
            DiagnosticSeverity.WARNING,
            code,
            message,
            source,
        )

    def info(
        self,
        code: str,
        message: str,
        source: str | None = None,
    ) -> None:
        """
        Add an informational diagnostic.
        """

        self.add(
            DiagnosticSeverity.INFO,
            code,
            message,
            source,
        )

    # =========================================================================
    # Queries
    # =========================================================================

    def has_errors(self) -> bool:
        """
        Return True if at least one error exists.
        """

        return any(
            item.severity is DiagnosticSeverity.ERROR
            for item in self._items
        )

    def has_warnings(self) -> bool:
        """
        Return True if at least one warning exists.
        """

        return any(
            item.severity is DiagnosticSeverity.WARNING
            for item in self._items
        )

    def has_info(self) -> bool:
        """
        Return True if at least one informational message exists.
        """

        return any(
            item.severity is DiagnosticSeverity.INFO
            for item in self._items
        )

    def errors(self) -> list[Diagnostic]:
        """
        Return all error diagnostics.
        """

        return [
            item
            for item in self._items
            if item.severity is DiagnosticSeverity.ERROR
        ]

    def warnings(self) -> list[Diagnostic]:
        """
        Return all warning diagnostics.
        """

        return [
            item
            for item in self._items
            if item.severity is DiagnosticSeverity.WARNING
        ]

    def infos(self) -> list[Diagnostic]:
        """
        Return all informational diagnostics.
        """

        return [
            item
            for item in self._items
            if item.severity is DiagnosticSeverity.INFO
        ]

    # =========================================================================
    # Management
    # =========================================================================

    def clear(self) -> None:
        """
        Remove all diagnostics.
        """

        self._items.clear()

    # =========================================================================
    # Collection Protocol
    # =========================================================================

    def __len__(self) -> int:
        """
        Return the number of diagnostics.
        """

        return len(self._items)

    def __iter__(self) -> Iterator[Diagnostic]:
        """
        Iterate over diagnostics.
        """

        return iter(self._items)