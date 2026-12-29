import enum
import pickle

import pytest

from described_enum import DescribedEnum
from tests.enums import Planet


@pytest.mark.parametrize(
    ("member", "name", "value", "description"),
    [
        (Planet.MERCURY, "MERCURY", 1, "The smallest planet"),
        (Planet.VENUS, "VENUS", "venus", "The hottest planet"),
        (Planet.EARTH, "EARTH", (3, "earth"), "Our home"),
    ],
)
def test_member(member: Planet, name: str, value: object, description: str) -> None:
    assert member.name == name
    assert member.value == value
    assert member.description == description


def test_member_without_description() -> None:
    assert Planet.MARS.value == 4.0
    assert Planet.MARS.description is None


def test_lookup_by_value() -> None:
    assert Planet(1) is Planet.MERCURY
    assert Planet("venus") is Planet.VENUS
    assert Planet((3, "earth")) is Planet.EARTH
    assert Planet(4.0) is Planet.MARS


def test_lookup_by_name() -> None:
    assert Planet["EARTH"] is Planet.EARTH


def test_lookup_by_description_fails() -> None:
    with pytest.raises(ValueError, match="is not a valid Planet"):
        Planet("Our home")


def test_members() -> None:
    assert list(Planet) == [Planet.MERCURY, Planet.VENUS, Planet.EARTH, Planet.MARS]


def test_is_enum() -> None:
    assert isinstance(Planet.EARTH, enum.Enum)
    value: object = Planet.MERCURY
    assert value != 1


def test_description_is_read_only() -> None:
    with pytest.raises(AttributeError):
        Planet.EARTH.description = "Another description"  # type: ignore[misc]


def test_pickle() -> None:
    assert pickle.loads(pickle.dumps(Planet.EARTH)) is Planet.EARTH  # noqa: S301


def test_alias() -> None:
    class Answer(DescribedEnum):
        YES = True, "Positive answer"
        Y = True, "Short positive answer"

    assert Answer["Y"] is Answer.YES
    assert Answer["Y"].description == "Positive answer"


def test_tuple_value_needs_description() -> None:
    with pytest.raises(TypeError, match="Description must be of type str or None, got int 0"):

        class Point(DescribedEnum):
            ORIGIN = (0, 0)


def test_tuple_value_without_description() -> None:
    class Point(DescribedEnum):
        ORIGIN = (0, 0), None

    assert Point.ORIGIN.value == (0, 0)
    assert Point.ORIGIN.description is None


def test_auto() -> None:
    class Color(DescribedEnum):
        RED = enum.auto(), "Red colour"
        GREEN = enum.auto()

    assert Color.RED.value == 1
    assert Color.RED.description == "Red colour"
    assert Color.GREEN.value == 2
    assert Color.GREEN.description is None
