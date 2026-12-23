# generated from process group markuplevel
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MarkupLevel(IntEnum):

    UNKNOWN = 0
    Unknown = UNKNOWN
    INLINE = 1
    Inline = INLINE
    BLOCK = 2
    Block = BLOCK
    ROW = 3
    Row = ROW
    CELL = 4
    Cell = CELL

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MarkupLevel.name = _api.names({'BLOCK': 'Block', 'CELL': 'Cell', 'INLINE': 'Inline', 'ROW': 'Row', 'UNKNOWN': 'Unknown'})
