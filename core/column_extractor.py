"""Core logic of the column extractor tool (no GUI here)."""


def extract_column(text, column, delimiter, ignore_empty_lines=True, ignore_missing_values=True):
    """Return the values of one column from delimited text.

    `column` is 1-based (1 = first column). Values are stripped.
    - ignore_empty_lines: skip blank lines when True.
    - ignore_missing_values: skip lines whose selected column is absent
      or empty when True; otherwise they yield an empty string.
    Raises ValueError if `column` is not a positive integer.
    """
    if not isinstance(column, int) or column < 1:
        raise ValueError("column must be a positive integer")

    values = []
    for line in text.splitlines():
        if ignore_empty_lines and not line.strip():
            continue
        fields = line.split(delimiter)
        value = fields[column - 1].strip() if len(fields) >= column else ""
        if ignore_missing_values and value == "":
            continue
        values.append(value)
    return values
