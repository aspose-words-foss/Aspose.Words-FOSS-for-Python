# generated from process group styletype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class StyleType(IntEnum):

    PARAGRAPH = 1
    Paragraph = PARAGRAPH
    CHARACTER = 2
    Character = CHARACTER
    TABLE = 3
    Table = TABLE
    LIST = 4
    List = LIST

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


StyleType.name = _api.names({'CHARACTER': 'Character', 'LIST': 'List', 'PARAGRAPH': 'Paragraph', 'TABLE': 'Table'})
