"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
shared.exceptions.storage_exception

Purpose
-------

Storage backend exceptions.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from .builder_exception import BuilderException


class StorageException(BuilderException):
    """
    Raised when a storage operation fails.
    """