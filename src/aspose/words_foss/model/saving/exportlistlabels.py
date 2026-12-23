# generated from process group exportlistlabels
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ExportListLabels(IntEnum):

    AUTO = 0
    Auto = AUTO
    AS_INLINE_TEXT = 1
    AsInlineText = AS_INLINE_TEXT
    BY_HTML_TAGS = 2
    ByHtmlTags = BY_HTML_TAGS

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ExportListLabels.name = _api.names({'AS_INLINE_TEXT': 'AsInlineText', 'AUTO': 'Auto', 'BY_HTML_TAGS': 'ByHtmlTags'})
