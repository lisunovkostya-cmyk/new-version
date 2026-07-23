"""
===============================================================================
Knowledge Builder Engine
===============================================================================

Module
------
domain.enums.concept_type

Purpose
-------

Concept classification.

Author
------
Knowledge Builder Team
"""

from __future__ import annotations

from enum import StrEnum


class ConceptType(StrEnum):
    """
    Types of knowledge concepts.
    """

    COURSE = "course"
    MODULE = "module"
    LESSON = "lesson"

    CONCEPT = "concept"

    RULE = "rule"
    DEFINITION = "definition"

    EXAMPLE = "example"
    EXERCISE = "exercise"

    WORD = "word"
    PHRASE = "phrase"
    SENTENCE = "sentence"

    IMAGE = "image"
    AUDIO = "audio"
    VIDEO = "video"