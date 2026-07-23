"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.enums.relation_type

Purpose
-------

Relation types.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from enum import StrEnum


class RelationType(StrEnum):

    CONTAINS = "contains"

    PART_OF = "part_of"

    DEPENDS_ON = "depends_on"

    REFERENCES = "references"

    EXPLAINS = "explains"

    USES = "uses"

    NEXT = "next"

    PREVIOUS = "previous"

    SYNONYM = "synonym"

    ANTONYM = "antonym"

    TRANSLATION = "translation"

    RELATED = "related"