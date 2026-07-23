"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
shared.exceptions.compiler_exception

Purpose
-------

Compiler-specific exceptions.
"""

from __future__ import annotations

from .builder_exception import BuilderException


class CompilerException(BuilderException):
    """
    Raised when compilation fails.
    """