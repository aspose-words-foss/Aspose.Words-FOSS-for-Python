# generated from process group relativeverticalposition
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class RelativeVerticalPosition(IntEnum):

    MARGIN = 0
    Margin = MARGIN
    PAGE = 1
    Page = PAGE
    PARAGRAPH = 2
    Paragraph = PARAGRAPH
    LINE = 3
    Line = LINE
    TOP_MARGIN = 4
    TopMargin = TOP_MARGIN
    BOTTOM_MARGIN = 5
    BottomMargin = BOTTOM_MARGIN
    INSIDE_MARGIN = 6
    InsideMargin = INSIDE_MARGIN
    OUTSIDE_MARGIN = 7
    OutsideMargin = OUTSIDE_MARGIN
    TABLE_DEFAULT = 0
    TableDefault = TABLE_DEFAULT
    TEXT_FRAME_DEFAULT = 2
    TextFrameDefault = TEXT_FRAME_DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


RelativeVerticalPosition.name = _api.names({'BOTTOM_MARGIN': 'BottomMargin', 'INSIDE_MARGIN': 'InsideMargin', 'LINE': 'Line', 'MARGIN': 'Margin', 'OUTSIDE_MARGIN': 'OutsideMargin', 'PAGE': 'Page', 'PARAGRAPH': 'Paragraph', 'TABLE_DEFAULT': 'TableDefault', 'TEXT_FRAME_DEFAULT': 'TextFrameDefault', 'TOP_MARGIN': 'TopMargin'})
