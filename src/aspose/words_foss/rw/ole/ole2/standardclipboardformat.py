# generated from process group standardclipboardformat
from __future__ import annotations
from enum import IntEnum

class StandardClipboardFormat(IntEnum):

    None_ = 1
    Bitmap = 2
    MetafilePict = 3
    Dib = 8
    EnhMetafile = 14

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
