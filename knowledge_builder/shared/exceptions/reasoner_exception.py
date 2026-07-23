"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
shared.exceptions.reasoner_exception

Purpose
-------

Reasoning engine exceptions.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from .builder_exception import BuilderException


class ReasonerException(BuilderException):
    """
    Raised when the reasoning engine fails.
    """