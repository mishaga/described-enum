# described-enum

Python Enums with `description` property


## Install

### With pip

```bash
pip install described-enum
```

### With uv

```bash
uv add described-enum
```


## Classes

* `DescribedEnum` – child class of `enum.Enum`
* `DescribedIntEnum` – child class of `enum.IntEnum`
* `DescribedStrEnum` – child class of `enum.StrEnum`


## Usage examples

```python
from described_enum import DescribedIntEnum, DescribedStrEnum


class TaskStatus(DescribedIntEnum):
    PENDING = 1, "Task was created / enqueued"
    RUNNING = 2, "Working on the task"
    DONE = 3, "Success"
    FAILED = 4, "Task failed"


print(TaskStatus.RUNNING.name)  # will print str 'RUNNING'
print(TaskStatus.RUNNING.value)  # will print int 2
print(TaskStatus.RUNNING.description)  # will print str 'Working on the task'


class Format(DescribedStrEnum):
    XML = "xml", "Extensible Markup Language"
    JSON = "json", "JavaScript Object Notation"
    TOML = "toml", "Tom's Obvious, Minimal Language"
    YAML = "yml", "YAML Ain't Markup Language"


print(Format.YAML.name)  # will print str 'YAML'
print(Format.YAML.value)  # will print str 'yml'
print(Format.YAML.description)  # will print str "YAML Ain't Markup Language"
```

`DescribedEnum` accepts values of any type:

```python
from described_enum import DescribedEnum


class Planet(DescribedEnum):
    MERCURY = 1, "The smallest planet"
    VENUS = "venus", "The hottest planet"
    EARTH = (3, "earth"), "Our home"


print(Planet.EARTH.value)  # will print tuple (3, 'earth')
print(Planet.EARTH.description)  # will print str 'Our home'
```

The description is optional. If it is omitted, `description` is `None`:

```python
from described_enum import DescribedStrEnum


class Color(DescribedStrEnum):
    RED = "red", "The color of blood"
    GREEN = "green"


print(Color.RED.description)  # will print str 'The color of blood'
print(Color.GREEN.value)  # will print str 'green'
print(Color.GREEN.description)  # will print None
```


## Notes

* The description is optional: a member without it has `description` equal to `None`
* The description must be a `str` or `None`, otherwise `TypeError` is raised
* A tuple value always needs a description, because the second item of a tuple is taken as the description.
  If a member has no description, write `None` explicitly:

  ```python
  class Point(DescribedEnum):
      ORIGIN = (0, 0), None  # value is (0, 0); `ORIGIN = (0, 0)` would raise TypeError
  ```

* Lookup works by value, not by description: `Format("json")` returns `Format.JSON`
* Aliases (members with the same value) keep the description of the first member
