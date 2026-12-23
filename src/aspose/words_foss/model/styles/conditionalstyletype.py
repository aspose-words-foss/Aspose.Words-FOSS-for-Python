# generated from process group conditionalstyletype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ConditionalStyleType(IntEnum):

    FIRST_ROW = 0
    FirstRow = FIRST_ROW
    FIRST_COLUMN = 1
    FirstColumn = FIRST_COLUMN
    LAST_ROW = 2
    LastRow = LAST_ROW
    LAST_COLUMN = 3
    LastColumn = LAST_COLUMN
    ODD_ROW_BANDING = 4
    OddRowBanding = ODD_ROW_BANDING
    ODD_COLUMN_BANDING = 5
    OddColumnBanding = ODD_COLUMN_BANDING
    EVEN_ROW_BANDING = 6
    EvenRowBanding = EVEN_ROW_BANDING
    EVEN_COLUMN_BANDING = 7
    EvenColumnBanding = EVEN_COLUMN_BANDING
    TOP_LEFT_CELL = 8
    TopLeftCell = TOP_LEFT_CELL
    TOP_RIGHT_CELL = 9
    TopRightCell = TOP_RIGHT_CELL
    BOTTOM_LEFT_CELL = 10
    BottomLeftCell = BOTTOM_LEFT_CELL
    BOTTOM_RIGHT_CELL = 11
    BottomRightCell = BOTTOM_RIGHT_CELL

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ConditionalStyleType.name = _api.names({'BOTTOM_LEFT_CELL': 'BottomLeftCell', 'BOTTOM_RIGHT_CELL': 'BottomRightCell', 'EVEN_COLUMN_BANDING': 'EvenColumnBanding', 'EVEN_ROW_BANDING': 'EvenRowBanding', 'FIRST_COLUMN': 'FirstColumn', 'FIRST_ROW': 'FirstRow', 'LAST_COLUMN': 'LastColumn', 'LAST_ROW': 'LastRow', 'ODD_COLUMN_BANDING': 'OddColumnBanding', 'ODD_ROW_BANDING': 'OddRowBanding', 'TOP_LEFT_CELL': 'TopLeftCell', 'TOP_RIGHT_CELL': 'TopRightCell'})
