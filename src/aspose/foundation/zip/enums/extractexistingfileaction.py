# generated from process group extractexistingfileaction
from __future__ import annotations
from enum import IntEnum

class ExtractExistingFileAction(IntEnum):

    Throw = 0
    OverwriteSilently = 1
    DoNotOverwrite = 2
    InvokeExtractProgressEvent = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
