import enum
import pickle

import pytest

from described_enum import DescribedIntEnum
from tests.enums import TaskStatus


@pytest.mark.parametrize(
    ("member", "name", "value", "description"),
    [
        (TaskStatus.PENDING, "PENDING", 1, "Task was created / enqueued"),
        (TaskStatus.RUNNING, "RUNNING", 2, "Working on the task"),
        (TaskStatus.DONE, "DONE", 3, "Success"),
    ],
)
def test_member(member: TaskStatus, name: str, value: int, description: str) -> None:
    assert member.name == name
    assert member.value == value
    assert member.description == description


def test_member_without_description() -> None:
    assert TaskStatus.FAILED.value == 4
    assert TaskStatus.FAILED.description is None


def test_lookup_by_value() -> None:
    assert TaskStatus(2) is TaskStatus.RUNNING


def test_lookup_by_name() -> None:
    assert TaskStatus["DONE"] is TaskStatus.DONE


def test_members() -> None:
    assert list(TaskStatus) == [TaskStatus.PENDING, TaskStatus.RUNNING, TaskStatus.DONE, TaskStatus.FAILED]


def test_is_int() -> None:
    assert isinstance(TaskStatus.RUNNING, int)
    assert isinstance(TaskStatus.RUNNING, enum.IntEnum)
    value: int = TaskStatus.RUNNING
    assert value == 2
    assert TaskStatus.RUNNING + 1 == 3
    assert TaskStatus.PENDING < TaskStatus.DONE
    assert int(TaskStatus.DONE) == 3
    assert str(TaskStatus.DONE) == "3"
    assert f"{TaskStatus.DONE}" == "3"


def test_description_is_read_only() -> None:
    with pytest.raises(AttributeError):
        TaskStatus.DONE.description = "Another description"  # type: ignore[misc]


def test_pickle() -> None:
    assert pickle.loads(pickle.dumps(TaskStatus.DONE)) is TaskStatus.DONE  # noqa: S301


def test_value_of_wrong_type() -> None:
    with pytest.raises(TypeError, match="Value must be of type int, got str '1'"):

        class WrongStatus(DescribedIntEnum):
            ONE = "1", "One"


def test_description_of_wrong_type() -> None:
    with pytest.raises(TypeError, match="Description must be of type str or None, got int 2"):

        class WrongStatus(DescribedIntEnum):
            ONE = 1, 2


def test_value_is_plain_int() -> None:
    class Answer(DescribedIntEnum):
        YES = True, "Positive answer"
        DONE = TaskStatus.DONE, "Same value as TaskStatus.DONE"

    assert Answer.YES.value == 1
    assert type(Answer.YES.value) is int
    assert type(Answer.DONE.value) is int
    assert Answer(3) is Answer.DONE


def test_auto() -> None:
    class Priority(DescribedIntEnum):
        LOW = enum.auto(), "Low priority"
        HIGH = enum.auto()

    assert Priority.LOW.value == 1
    assert Priority.LOW.description == "Low priority"
    assert Priority.HIGH.value == 2
    assert Priority.HIGH.description is None
