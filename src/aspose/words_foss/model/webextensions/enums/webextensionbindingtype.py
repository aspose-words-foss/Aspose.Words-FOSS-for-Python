# generated from process group webextensionbindingtype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class WebExtensionBindingType(IntEnum):

    MATRIX = 0
    Matrix = MATRIX
    TABLE = 1
    Table = TABLE
    TEXT = 2
    Text = TEXT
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


WebExtensionBindingType.name = _api.names({'DEFAULT': 'Default', 'MATRIX': 'Matrix', 'TABLE': 'Table', 'TEXT': 'Text'})
