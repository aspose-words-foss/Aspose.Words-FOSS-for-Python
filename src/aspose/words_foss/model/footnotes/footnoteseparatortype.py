# generated from process group footnoteseparatortype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class FootnoteSeparatorType(IntEnum):

    FOOTNOTE_SEPARATOR = 0
    FootnoteSeparator = FOOTNOTE_SEPARATOR
    FOOTNOTE_CONTINUATION_SEPARATOR = 1
    FootnoteContinuationSeparator = FOOTNOTE_CONTINUATION_SEPARATOR
    FOOTNOTE_CONTINUATION_NOTICE = 2
    FootnoteContinuationNotice = FOOTNOTE_CONTINUATION_NOTICE
    ENDNOTE_SEPARATOR = 3
    EndnoteSeparator = ENDNOTE_SEPARATOR
    ENDNOTE_CONTINUATION_SEPARATOR = 4
    EndnoteContinuationSeparator = ENDNOTE_CONTINUATION_SEPARATOR
    ENDNOTE_CONTINUATION_NOTICE = 5
    EndnoteContinuationNotice = ENDNOTE_CONTINUATION_NOTICE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


FootnoteSeparatorType.name = _api.names({'ENDNOTE_CONTINUATION_NOTICE': 'EndnoteContinuationNotice', 'ENDNOTE_CONTINUATION_SEPARATOR': 'EndnoteContinuationSeparator', 'ENDNOTE_SEPARATOR': 'EndnoteSeparator', 'FOOTNOTE_CONTINUATION_NOTICE': 'FootnoteContinuationNotice', 'FOOTNOTE_CONTINUATION_SEPARATOR': 'FootnoteContinuationSeparator', 'FOOTNOTE_SEPARATOR': 'FootnoteSeparator'})
