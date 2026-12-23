# generated from process group sdtappearance
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class SdtAppearance(IntEnum):

    BOUNDING_BOX = 0
    BoundingBox = BOUNDING_BOX
    TAGS = 1
    Tags = TAGS
    HIDDEN = 2
    Hidden = HIDDEN
    DEFAULT = 0
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


SdtAppearance.name = _api.names({'BOUNDING_BOX': 'BoundingBox', 'DEFAULT': 'Default', 'HIDDEN': 'Hidden', 'TAGS': 'Tags'})
