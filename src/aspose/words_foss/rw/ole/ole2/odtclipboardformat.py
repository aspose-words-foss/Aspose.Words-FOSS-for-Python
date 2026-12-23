# generated from process group odtclipboardformat
from __future__ import annotations
from enum import IntEnum

class OdtClipboardFormat(IntEnum):

    None_ = 0
    Rtf = 1
    Text = 2
    Metafile = 3
    Bitmap = 4
    Dib = 5
    Html = 10
    UnicodeText = 20

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
