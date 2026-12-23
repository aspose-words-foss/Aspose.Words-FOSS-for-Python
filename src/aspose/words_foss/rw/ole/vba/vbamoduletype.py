# generated from process group vbamoduletype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class VbaModuleType(IntEnum):

    DOCUMENT_MODULE = 0
    DocumentModule = DOCUMENT_MODULE
    PROCEDURAL_MODULE = 1
    ProceduralModule = PROCEDURAL_MODULE
    CLASS_MODULE = 2
    ClassModule = CLASS_MODULE
    DESIGNER_MODULE = 3
    DesignerModule = DESIGNER_MODULE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


VbaModuleType.name = _api.names({'CLASS_MODULE': 'ClassModule', 'DESIGNER_MODULE': 'DesignerModule', 'DOCUMENT_MODULE': 'DocumentModule', 'PROCEDURAL_MODULE': 'ProceduralModule'})
