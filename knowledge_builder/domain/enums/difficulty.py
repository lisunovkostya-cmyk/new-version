"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.enums.difficulty

Purpose
-------

Learning difficulty levels.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from enum import IntEnum


class Difficulty(IntEnum):

    BEGINNER = 1

    ELEMENTARY = 2

    INTERMEDIATE = 3

    ADVANCED = 4

    EXPERT = 5