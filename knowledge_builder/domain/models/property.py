"""
Knowledge Builder Engine
models.property

Описание свойства любой сущности.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class Property:
    """
    Универсальное свойство объекта.

    Используется Concept, Relation,
    Lesson, Exercise и другими сущностями.
    """

    name: str

    value: Any

    data_type: str = "string"

    description: str = ""

    unit: str | None = None

    required: bool = False

    readonly: bool = False

    searchable: bool = True

    indexed: bool = False

    nullable: bool = True

    default: Any = None

    def validate(self) -> bool:
        """
        Проверка корректности значения.
        """

        if self.required and self.value is None:
            return False

        if not self.nullable and self.value is None:
            return False

        return True

    def set_value(self, value: Any) -> None:
        """
        Изменить значение свойства.
        """

        if self.readonly:
            raise ValueError(
                f"Property '{self.name}' is read-only."
            )

        self.value = value

    def reset(self) -> None:
        """
        Сбросить значение.
        """

        self.value = self.default

    def to_dict(self) -> dict:
        """
        Преобразование в словарь.
        """

        return {
            "name": self.name,
            "value": self.value,
            "data_type": self.data_type,
            "description": self.description,
            "unit": self.unit,
            "required": self.required,
            "readonly": self.readonly,
            "searchable": self.searchable,
            "indexed": self.indexed,
            "nullable": self.nullable,
            "default": self.default,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Property":
        """
        Создание объекта из словаря.
        """

        return cls(
            name=data["name"],
            value=data.get("value"),
            data_type=data.get("data_type", "string"),
            description=data.get("description", ""),
            unit=data.get("unit"),
            required=data.get("required", False),
            readonly=data.get("readonly", False),
            searchable=data.get("searchable", True),
            indexed=data.get("indexed", False),
            nullable=data.get("nullable", True),
            default=data.get("default"),
        )

    def __str__(self) -> str:
        return f"{self.name}={self.value}"

    def __repr__(self) -> str:
        return (
            f"Property("
            f"name={self.name!r}, "
            f"value={self.value!r})"
        )