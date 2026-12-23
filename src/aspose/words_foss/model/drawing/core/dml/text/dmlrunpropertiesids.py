# generated from process group dmlrunpropertiesids
from __future__ import annotations
from enum import IntEnum

class DmlRunPropertiesIds(IntEnum):

    AlternativeLanguage = 0
    Bold = 1
    Baseline = 2
    BookmarkLinkTarget = 3
    Capitalization = 4
    IsDirty = 5
    HasSpellingError = 6
    Italics = 7
    Kerning = 8
    Kumimoji = 9
    Language = 10
    NoProofing = 11
    NormalizeHeights = 12
    SmartTagsClean = 13
    SmartTagID = 14
    Spacing = 15
    Strikethrough = 16
    FontSize = 17
    Underline = 18
    Fill = 19
    Outline = 20
    HighlightColor = 21
    LatinFont = 22
    EastAsianFont = 23
    SymbolFont = 24
    ComplexScriptFont = 25
    HlinkClick = 26
    HlinkHover = 27
    Rtl = 28
    UnderlineFill = 29
    UnderlineFillTx = 30
    UnderlineStroke = 31
    UnderlineStrokeTx = 32
    RightToLeftFlowDirection = 33
    Extensions = 34

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
