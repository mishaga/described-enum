import enum
import pickle

import pytest

from described_enum import DescribedStrEnum
from tests.enums import Format


@pytest.mark.parametrize(
    ("member", "name", "value", "description"),
    [
        (Format.XML, "XML", "xml", "Extensible Markup Language"),
        (Format.JSON, "JSON", "json", "JavaScript Object Notation"),
        (Format.TOML, "TOML", "toml", "Tom's Obvious, Minimal Language"),
    ],
)
def test_member(member: Format, name: str, value: str, description: str) -> None:
    assert member.name == name
    assert member.value == value
    assert member.description == description


def test_member_without_description() -> None:
    assert Format.YAML.value == "yml"
    assert Format.YAML.description is None


def test_lookup_by_value() -> None:
    assert Format("json") is Format.JSON


def test_lookup_by_name() -> None:
    assert Format["TOML"] is Format.TOML


def test_members() -> None:
    assert list(Format) == [Format.XML, Format.JSON, Format.TOML, Format.YAML]


def test_is_str() -> None:
    assert isinstance(Format.JSON, str)
    assert isinstance(Format.JSON, enum.StrEnum)
    value: str = Format.JSON
    assert value == "json"
    assert Format.JSON.upper() == "JSON"
    assert str(Format.JSON) == "json"
    assert f"{Format.JSON}" == "json"


def test_description_is_read_only() -> None:
    with pytest.raises(AttributeError):
        Format.JSON.description = "Another description"  # type: ignore[misc]


def test_pickle() -> None:
    assert pickle.loads(pickle.dumps(Format.JSON)) is Format.JSON  # noqa: S301


def test_value_of_wrong_type() -> None:
    with pytest.raises(TypeError, match="Value must be of type str, got int 1"):

        class WrongFormat(DescribedStrEnum):
            ONE = 1, "One"


def test_description_of_wrong_type() -> None:
    with pytest.raises(TypeError, match="Description must be of type str or None, got int 1"):

        class WrongFormat(DescribedStrEnum):
            ONE = "one", 1


def test_value_is_plain_str() -> None:
    class Alias(DescribedStrEnum):
        JSON = Format.JSON, "Same value as Format.JSON"

    assert Alias.JSON.value == "json"
    assert type(Alias.JSON.value) is str
    assert Alias("json") is Alias.JSON


def test_auto() -> None:
    class Color(DescribedStrEnum):
        RED = enum.auto(), "Red colour"
        GREEN = enum.auto()

    assert Color.RED.value == "red"
    assert Color.RED.description == "Red colour"
    assert Color.GREEN.value == "green"
    assert Color.GREEN.description is None
