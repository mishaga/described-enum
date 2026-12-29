import enum
from typing import Self

from ._validators import validate_description


class DescribedIntEnum(enum.IntEnum):
    """IntEnum whose members have a description."""

    _description_: str | None

    def __new__(cls, value: int, description: str | None = None) -> Self:
        """Create a member with an int value and an optional description."""
        if not isinstance(value, int):
            msg = f"Value must be of type int, got {type(value).__name__} {value!r}"
            raise TypeError(msg)

        # like enum.IntEnum: the value is a plain int, not a subclass (e.g. bool or another enum member)
        value = int(value)
        obj = int.__new__(cls, value)
        obj._value_ = value
        obj._description_ = validate_description(description)
        return obj

    @enum.property
    def description(self) -> str | None:
        """Description for the member."""
        return self._description_
