from abc import ABC, abstractmethod

from .validation_result import ValidationResult


class ValidationRule(ABC):

    @abstractmethod
    def validate(
        self,
        obj,
        result: ValidationResult,
    ) -> None:
        ...