import enum
from typing import Self

from ._validators import validate_description


class DescribedStrEnum(enum.StrEnum):
    """StrEnum whose members have a description."""

    _description_: str | None

    def __new__(cls, value: str, description: str | None = None) -> Self:
        """Create a member with a str value and an optional description."""
        if not isinstance(value, str):
            msg = f"Value must be of type str, got {type(value).__name__} {value!r}"
            raise TypeError(msg)

        # like enum.StrEnum: the value is a plain str, not a subclass (e.g. another enum member)
        value = str(value)
        obj = str.__new__(cls, value)
        obj._value_ = value
        obj._description_ = validate_description(description)
        return obj

    @enum.property
    def description(self) -> str | None:
        """Description for the member."""
        return self._description_
