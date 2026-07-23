from dataclasses import dataclass


@dataclass(slots=True)
class ValidationError:
    """
    Describes a validation error.
    """

    field: str
    message: str
    code: str | None = None