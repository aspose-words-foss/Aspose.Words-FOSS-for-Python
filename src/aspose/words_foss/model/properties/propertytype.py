# generated from process group propertytype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class PropertyType(IntEnum):

    BOOLEAN = 0
    Boolean = BOOLEAN
    DATE_TIME = 1
    DateTime = DATE_TIME
    DOUBLE = 2
    Double = DOUBLE
    NUMBER = 3
    Number = NUMBER
    STRING = 4
    String = STRING
    STRING_ARRAY = 5
    StringArray = STRING_ARRAY
    OBJECT_ARRAY = 6
    ObjectArray = OBJECT_ARRAY
    BYTE_ARRAY = 7
    ByteArray = BYTE_ARRAY
    OTHER = 8
    Other = OTHER

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


PropertyType.name = _api.names({'BOOLEAN': 'Boolean', 'BYTE_ARRAY': 'ByteArray', 'DATE_TIME': 'DateTime', 'DOUBLE': 'Double', 'NUMBER': 'Number', 'OBJECT_ARRAY': 'ObjectArray', 'OTHER': 'Other', 'STRING': 'String', 'STRING_ARRAY': 'StringArray'})
