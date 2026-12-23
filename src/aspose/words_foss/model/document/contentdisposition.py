# generated from process group contentdisposition
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ContentDisposition(IntEnum):

    ATTACHMENT = 0
    Attachment = ATTACHMENT
    INLINE = 1
    Inline = INLINE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ContentDisposition.name = _api.names({'ATTACHMENT': 'Attachment', 'INLINE': 'Inline'})
