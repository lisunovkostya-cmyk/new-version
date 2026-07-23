"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
shared.exceptions.builder_exception

Purpose
-------

Base exception for the Knowledge Builder Engine.

All project-specific exceptions should inherit from BuilderException.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations


class BuilderException(Exception):
    """
    Base exception for the Knowledge Builder Engine.

    Parameters
    ----------
    message : str
        Human-readable error description.
    """

    def __init__(self, message: str) -> None:
        super().__init__(message)