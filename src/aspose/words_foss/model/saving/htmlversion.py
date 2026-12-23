# generated from process group htmlversion
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class HtmlVersion(IntEnum):

    XHTML = 0
    Xhtml = XHTML
    HTML5 = 1
    Html5 = HTML5

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


HtmlVersion.name = _api.names({'HTML5': 'Html5', 'XHTML': 'Xhtml'})
