# generated from process group revisiontype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class RevisionType(IntEnum):

    INSERTION = 0
    Insertion = INSERTION
    DELETION = 1
    Deletion = DELETION
    FORMAT_CHANGE = 2
    FormatChange = FORMAT_CHANGE
    STYLE_DEFINITION_CHANGE = 3
    StyleDefinitionChange = STYLE_DEFINITION_CHANGE
    MOVING = 4
    Moving = MOVING

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


RevisionType.name = _api.names({'DELETION': 'Deletion', 'FORMAT_CHANGE': 'FormatChange', 'INSERTION': 'Insertion', 'MOVING': 'Moving', 'STYLE_DEFINITION_CHANGE': 'StyleDefinitionChange'})
