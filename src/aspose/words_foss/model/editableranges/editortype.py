# generated from process group editortype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class EditorType(IntEnum):

    UNSPECIFIED = 0
    Unspecified = UNSPECIFIED
    ADMINISTRATORS = 1
    Administrators = ADMINISTRATORS
    CONTRIBUTORS = 2
    Contributors = CONTRIBUTORS
    CURRENT = 3
    Current = CURRENT
    EDITORS = 4
    Editors = EDITORS
    EVERYONE = 5
    Everyone = EVERYONE
    NONE = 6
    None_ = NONE
    OWNERS = 7
    Owners = OWNERS
    DEFAULT = 0
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


EditorType.name = _api.names({'ADMINISTRATORS': 'Administrators', 'CONTRIBUTORS': 'Contributors', 'CURRENT': 'Current', 'DEFAULT': 'Default', 'EDITORS': 'Editors', 'EVERYONE': 'Everyone', 'NONE': 'None_', 'OWNERS': 'Owners', 'UNSPECIFIED': 'Unspecified'})
