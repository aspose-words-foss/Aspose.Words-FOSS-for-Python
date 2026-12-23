# generated from process group breaktype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class BreakType(IntEnum):

    PARAGRAPH_BREAK = 0
    ParagraphBreak = PARAGRAPH_BREAK
    PAGE_BREAK = 1
    PageBreak = PAGE_BREAK
    COLUMN_BREAK = 2
    ColumnBreak = COLUMN_BREAK
    SECTION_BREAK_CONTINUOUS = 3
    SectionBreakContinuous = SECTION_BREAK_CONTINUOUS
    SECTION_BREAK_NEW_COLUMN = 4
    SectionBreakNewColumn = SECTION_BREAK_NEW_COLUMN
    SECTION_BREAK_NEW_PAGE = 5
    SectionBreakNewPage = SECTION_BREAK_NEW_PAGE
    SECTION_BREAK_EVEN_PAGE = 6
    SectionBreakEvenPage = SECTION_BREAK_EVEN_PAGE
    SECTION_BREAK_ODD_PAGE = 7
    SectionBreakOddPage = SECTION_BREAK_ODD_PAGE
    LINE_BREAK = 8
    LineBreak = LINE_BREAK

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


BreakType.name = _api.names({'COLUMN_BREAK': 'ColumnBreak', 'LINE_BREAK': 'LineBreak', 'PAGE_BREAK': 'PageBreak', 'PARAGRAPH_BREAK': 'ParagraphBreak', 'SECTION_BREAK_CONTINUOUS': 'SectionBreakContinuous', 'SECTION_BREAK_EVEN_PAGE': 'SectionBreakEvenPage', 'SECTION_BREAK_NEW_COLUMN': 'SectionBreakNewColumn', 'SECTION_BREAK_NEW_PAGE': 'SectionBreakNewPage', 'SECTION_BREAK_ODD_PAGE': 'SectionBreakOddPage'})
