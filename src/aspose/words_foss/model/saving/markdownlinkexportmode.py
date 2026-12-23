# generated from process group markdownlinkexportmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MarkdownLinkExportMode(IntEnum):

    AUTO = 0
    Auto = AUTO
    INLINE = 1
    Inline = INLINE
    REFERENCE = 2
    Reference = REFERENCE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MarkdownLinkExportMode.name = _api.names({'AUTO': 'Auto', 'INLINE': 'Inline', 'REFERENCE': 'Reference'})
