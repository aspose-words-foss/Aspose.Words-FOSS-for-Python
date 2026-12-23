# generated from process group shapemarkuplanguage
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class ShapeMarkupLanguage(IntEnum):

    DML = 0
    Dml = DML
    VML = 1
    Vml = VML

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


ShapeMarkupLanguage.name = _api.names({'DML': 'Dml', 'VML': 'Vml'})
