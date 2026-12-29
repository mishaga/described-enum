"""Enums for tests."""

from described_enum import DescribedEnum, DescribedIntEnum, DescribedStrEnum


class Planet(DescribedEnum):
    """Enum with values of different types."""

    MERCURY = 1, "The smallest planet"
    VENUS = "venus", "The hottest planet"
    EARTH = (3, "earth"), "Our home"
    MARS = 4.0


class TaskStatus(DescribedIntEnum):
    """IntEnum from the README."""

    PENDING = 1, "Task was created / enqueued"
    RUNNING = 2, "Working on the task"
    DONE = 3, "Success"
    FAILED = 4


class Format(DescribedStrEnum):
    """StrEnum from the README."""

    XML = "xml", "Extensible Markup Language"
    JSON = "json", "JavaScript Object Notation"
    TOML = "toml", "Tom's Obvious, Minimal Language"
    YAML = "yml"
