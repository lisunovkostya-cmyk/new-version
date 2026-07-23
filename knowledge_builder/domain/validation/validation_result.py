from dataclasses import dataclass, field

from .validation_error import ValidationError


@dataclass(slots=True)
class ValidationResult:
    """
    Validation result.
    """

    errors: list[ValidationError] = field(default_factory=list)

    @property
    def is_valid(self) -> bool:
        return not self.errors

    def add(
        self,
        field: str,
        message: str,
        code: str | None = None,
    ) -> None:
        self.errors.append(
            ValidationError(
                field=field,
                message=message,
                code=code,
            )
        )