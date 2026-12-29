def validate_description(description: object) -> str | None:
    """Return the description if it is a str or None, otherwise raise TypeError.

    Catches a member whose value is a tuple written without a description:
    `ORIGIN = (0, 0)` would silently become value 0 with description 0.
    """
    if description is not None and not isinstance(description, str):
        msg = f"Description must be of type str or None, got {type(description).__name__} {description!r}"
        raise TypeError(msg)
    return description
