# generated from process group fontfstypepermissions
from __future__ import annotations
from enum import IntEnum

class FontFsTypePermissions(IntEnum):

    Installable = 0
    RestrictedLicense = 1
    PrintAndPreview = 2
    Editable = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
