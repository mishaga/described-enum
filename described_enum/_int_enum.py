import enum
from typing import Self


class DescribedIntEnum(enum.IntEnum):
    """IntEnum whose members have a description."""

    _description_: str | None

    def __new__(cls, value: int, description: str | None = None) -> Self:
        """Create a member with an int value and an optional description."""
        if not isinstance(value, int):
            msg = f"Value must be of type int, got {type(value).__name__} {value!r}"
            raise TypeError(msg)

        obj = int.__new__(cls, value)
        obj._value_ = value
        obj._description_ = description
        return obj

    @enum.property
    def description(self) -> str | None:
        """Description for the member."""
        return self._description_
