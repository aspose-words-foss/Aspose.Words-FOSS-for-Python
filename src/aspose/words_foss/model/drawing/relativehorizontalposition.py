# generated from process group relativehorizontalposition
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class RelativeHorizontalPosition(IntEnum):

    MARGIN = 0
    Margin = MARGIN
    PAGE = 1
    Page = PAGE
    COLUMN = 2
    Column = COLUMN
    CHARACTER = 3
    Character = CHARACTER
    LEFT_MARGIN = 4
    LeftMargin = LEFT_MARGIN
    RIGHT_MARGIN = 5
    RightMargin = RIGHT_MARGIN
    INSIDE_MARGIN = 6
    InsideMargin = INSIDE_MARGIN
    OUTSIDE_MARGIN = 7
    OutsideMargin = OUTSIDE_MARGIN
    DEFAULT = 2
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


RelativeHorizontalPosition.name = _api.names({'CHARACTER': 'Character', 'COLUMN': 'Column', 'DEFAULT': 'Default', 'INSIDE_MARGIN': 'InsideMargin', 'LEFT_MARGIN': 'LeftMargin', 'MARGIN': 'Margin', 'OUTSIDE_MARGIN': 'OutsideMargin', 'PAGE': 'Page', 'RIGHT_MARGIN': 'RightMargin'})
