"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
builder.logger

Purpose
-------
Simple console logger used during the build process.

===============================================================================
"""

from __future__ import annotations

from typing import ClassVar, TextIO
import sys

__all__ = [
    "Logger",
]


class Logger:
    """
    Simple console logger.
    """

    _stream: ClassVar[TextIO] = sys.stdout

    @classmethod
    def _write(
        cls,
        level: str,
        message: str,
    ) -> None:
        """
        Write a formatted log message.
        """

        print(
            f"[{level}] {message}",
            file=cls._stream,
        )

    @classmethod
    def info(
        cls,
        message: str,
    ) -> None:
        """
        Write an informational message.
        """

        cls._write("INFO", message)

    @classmethod
    def warning(
        cls,
        message: str,
    ) -> None:
        """
        Write a warning message.
        """

        cls._write("WARNING", message)

    @classmethod
    def error(
        cls,
        message: str,
    ) -> None:
        """
        Write an error message.
        """

        cls._write("ERROR", message)

    @classmethod
    def success(
        cls,
        message: str,
    ) -> None:
        """
        Write a success message.
        """

        cls._write("SUCCESS", message)

    @classmethod
    def separator(cls) -> None:
        """
        Print a separator line.
        """

        print(
            "-" * 50,
            file=cls._stream,
        )

    @classmethod
    def title(
        cls,
        message: str,
    ) -> None:
        """
        Print a section title.
        """

        print(file=cls._stream)
        print("=" * 50, file=cls._stream)
        print(message, file=cls._stream)
        print("=" * 50, file=cls._stream)