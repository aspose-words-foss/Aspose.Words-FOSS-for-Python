# generated from process group htmlcontroltype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class HtmlControlType(IntEnum):

    FORM_FIELD = 0
    FormField = FORM_FIELD
    STRUCTURED_DOCUMENT_TAG = 1
    StructuredDocumentTag = STRUCTURED_DOCUMENT_TAG

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


HtmlControlType.name = _api.names({'FORM_FIELD': 'FormField', 'STRUCTURED_DOCUMENT_TAG': 'StructuredDocumentTag'})
