# generated from process group resourcetype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ResourceType(IntEnum):

    IMAGE = 0
    Image = IMAGE
    FONT = 1
    Font = FONT
    CSS_STYLE_SHEET = 2
    CssStyleSheet = CSS_STYLE_SHEET
    DOCUMENT = 3
    Document = DOCUMENT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ResourceType.name = _api.names({'CSS_STYLE_SHEET': 'CssStyleSheet', 'DOCUMENT': 'Document', 'FONT': 'Font', 'IMAGE': 'Image'})
