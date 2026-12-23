# generated from process group textformfieldtype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class TextFormFieldType(IntEnum):

    REGULAR = 0
    Regular = REGULAR
    NUMBER = 1
    Number = NUMBER
    DATE = 2
    Date = DATE
    CURRENT_DATE = 3
    CurrentDate = CURRENT_DATE
    CURRENT_TIME = 4
    CurrentTime = CURRENT_TIME
    CALCULATED = 5
    Calculated = CALCULATED

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


TextFormFieldType.name = _api.names({'CALCULATED': 'Calculated', 'CURRENT_DATE': 'CurrentDate', 'CURRENT_TIME': 'CurrentTime', 'DATE': 'Date', 'NUMBER': 'Number', 'REGULAR': 'Regular'})
