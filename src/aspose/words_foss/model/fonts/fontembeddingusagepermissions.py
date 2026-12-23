# generated from process group fontembeddingusagepermissions
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FontEmbeddingUsagePermissions(IntEnum):

    INSTALLABLE = 0
    Installable = INSTALLABLE
    RESTRICTED_LICENSE = 1
    RestrictedLicense = RESTRICTED_LICENSE
    PRINT_AND_PREVIEW = 2
    PrintAndPreview = PRINT_AND_PREVIEW
    EDITABLE = 3
    Editable = EDITABLE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FontEmbeddingUsagePermissions.name = _api.names({'EDITABLE': 'Editable', 'INSTALLABLE': 'Installable', 'PRINT_AND_PREVIEW': 'PrintAndPreview', 'RESTRICTED_LICENSE': 'RestrictedLicense'})
