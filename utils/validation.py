"""Input validation helpers shared by tool windows."""


def parse_positive_int(raw):
    """Parse `raw` as a 1-based index. Raises ValueError if invalid."""
    value = int(raw)
    if value < 1:
        raise ValueError("value must be >= 1")
    return value
