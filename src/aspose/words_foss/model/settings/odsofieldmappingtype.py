# generated from process group odsofieldmappingtype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class OdsoFieldMappingType(IntEnum):

    COLUMN = 0
    Column = COLUMN
    NULL = 1
    Null = NULL
    DEFAULT = 1
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


OdsoFieldMappingType.name = _api.names({'COLUMN': 'Column', 'DEFAULT': 'Default', 'NULL': 'Null'})
