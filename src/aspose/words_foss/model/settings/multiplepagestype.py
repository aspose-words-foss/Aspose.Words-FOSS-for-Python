# generated from process group multiplepagestype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MultiplePagesType(IntEnum):

    NORMAL = 0
    Normal = NORMAL
    MIRROR_MARGINS = 1
    MirrorMargins = MIRROR_MARGINS
    TWO_PAGES_PER_SHEET = 2
    TwoPagesPerSheet = TWO_PAGES_PER_SHEET
    BOOK_FOLD_PRINTING = 3
    BookFoldPrinting = BOOK_FOLD_PRINTING
    BOOK_FOLD_PRINTING_REVERSE = 4
    BookFoldPrintingReverse = BOOK_FOLD_PRINTING_REVERSE
    DEFAULT = 0
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MultiplePagesType.name = _api.names({'BOOK_FOLD_PRINTING': 'BookFoldPrinting', 'BOOK_FOLD_PRINTING_REVERSE': 'BookFoldPrintingReverse', 'DEFAULT': 'Default', 'MIRROR_MARGINS': 'MirrorMargins', 'NORMAL': 'Normal', 'TWO_PAGES_PER_SHEET': 'TwoPagesPerSheet'})
