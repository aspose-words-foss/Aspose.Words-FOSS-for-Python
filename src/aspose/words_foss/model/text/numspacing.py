# generated from process group numspacing
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class NumSpacing(IntEnum):

    DEFAULT = 0
    Default = DEFAULT
    PROPORTIONAL = 1
    Proportional = PROPORTIONAL
    TABULAR = 2
    Tabular = TABULAR

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


NumSpacing.name = _api.names({'DEFAULT': 'Default', 'PROPORTIONAL': 'Proportional', 'TABULAR': 'Tabular'})
