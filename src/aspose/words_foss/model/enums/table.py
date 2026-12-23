"""Table-related enums."""


class FossPreferredWidthType:
    """Specifies the unit of measurement for the preferred width of a table or cell."""

    AUTO = 0
    PERCENT = 1
    POINTS = 2


class FossCellMerge:
    """Specifies how a cell in a table is merged with other cells.
    """

    NONE = 0
    FIRST = 1
    PREVIOUS = 2


class FossCellVerticalAlignment:
    """Specifies vertical justification of text inside a table cell.
    """

    TOP = 0
    CENTER = 1
    BOTTOM = 2
