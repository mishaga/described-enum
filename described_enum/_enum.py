import enum
from typing import Self

from ._validators import validate_description


class DescribedEnum(enum.Enum):
    """Enum whose members have a description."""

    _description_: str | None

    def __new__(cls, value: object, description: str | None = None) -> Self:
        """Create a member with a value and an optional description."""
        obj = object.__new__(cls)
        obj._value_ = value
        obj._description_ = validate_description(description)
        return obj

    @enum.property
    def description(self) -> str | None:
        """Description for the member."""
        return self._description_
