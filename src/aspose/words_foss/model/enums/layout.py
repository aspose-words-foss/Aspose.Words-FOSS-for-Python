"""Page and section layout enums."""


class FossHeightRule:
    """Specifies the rule for determining the height of an object.
    """

    AT_LEAST = 0
    """The height will be at least the specified height in points."""

    EXACTLY = 1
    """The height is specified exactly in points."""

    AUTO = 2
    """The height will grow automatically to accommodate all text."""


class FossSectionStart:
    """Specifies the type of break at the beginning of the section.
    """

    CONTINUOUS = 0
    NEW_COLUMN = 1
    NEW_PAGE = 2
    EVEN_PAGE = 3
    ODD_PAGE = 4


class FossOrientation:
    """Specifies page orientation.

    Values match ``aspose.words.Orientation`` exactly (``PORTRAIT`` is 1, not
    0 — the enum is 1-based upstream).
    """

    PORTRAIT = 1
    LANDSCAPE = 2
