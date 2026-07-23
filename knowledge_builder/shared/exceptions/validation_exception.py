"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
shared.exceptions.validation_exception

Purpose
-------

Validation-specific exceptions.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from .builder_exception import BuilderException


class ValidationException(BuilderException):
    """
    Raised when validation fails.
    """