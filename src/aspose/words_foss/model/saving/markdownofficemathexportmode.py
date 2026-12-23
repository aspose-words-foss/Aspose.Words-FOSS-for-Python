# generated from process group markdownofficemathexportmode
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MarkdownOfficeMathExportMode(IntEnum):

    TEXT = 0
    Text = TEXT
    IMAGE = 1
    Image = IMAGE
    MATH_ML = 2
    MathML = MATH_ML
    LATEX = 3
    Latex = LATEX
    MARK_IT_DOWN = 4
    MarkItDown = MARK_IT_DOWN

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MarkdownOfficeMathExportMode.name = _api.names({'IMAGE': 'Image', 'LATEX': 'Latex', 'MARK_IT_DOWN': 'MarkItDown', 'MATH_ML': 'MathML', 'TEXT': 'Text'})
