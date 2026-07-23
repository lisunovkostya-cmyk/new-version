"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
shared.exceptions.semantic_exception

Purpose
-------

Semantic analysis exceptions.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from .builder_exception import BuilderException


class SemanticException(BuilderException):
    """
    Raised when semantic analysis fails.
    """